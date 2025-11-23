# atm.py
from data_store import load_data, save_data
from utils import hash_pin, now_str
from errors import AuthenticationError, InsufficientFunds, InvalidAmount, AccountNotFound
from typing import Optional

class ATM:
    def __init__(self):
        self.data = load_data()
        self.current_account = None
        self.failed_attempts = {}
        self.max_failed = 5  # preparado para bloqueo por intentos

    def find_account(self, account_id: str) -> Optional[dict]:
        for acc in self.data.get("accounts", []):
            if acc.get("account_id") == str(account_id):
                return acc
        return None

    def login(self, account_id: str, pin: str) -> bool:
        if not account_id or not pin:
            raise AuthenticationError("ID y PIN requeridos")
        acc = self.find_account(account_id)
        if not acc:
            raise AccountNotFound("Cuenta no encontrada")
        # bloqueo simple: aumentar contador de fallos
        key = account_id
        if self.failed_attempts.get(key, 0) >= self.max_failed:
            raise AuthenticationError("Cuenta bloqueada por demasiados intentos")
        if acc.get("pin_hash") == hash_pin(pin):
            self.current_account = acc
            self.failed_attempts[key] = 0
            return True
        else:
            self.failed_attempts[key] = self.failed_attempts.get(key, 0) + 1
            raise AuthenticationError("PIN incorrecto")

    def logout(self):
        self.current_account = None

    def get_balance(self) -> float:
        if not self.current_account:
            return 0.0
        return float(self.current_account.get("balance", 0.0))

    def deposit(self, amount: float, note: str = "") -> bool:
        if not self.current_account:
            raise AccountNotFound("No hay cuenta activa")
        try:
            amount = float(amount)
        except Exception:
            raise InvalidAmount("Monto inválido")
        if amount <= 0:
            raise InvalidAmount("El monto debe ser mayor a 0")
        self.current_account["balance"] = round(self.get_balance() + amount, 2)
        self.current_account.setdefault("history", []).append({
            "type": "deposit",
            "amount": amount,
            "date": now_str(),
            "note": note
        })
        save_data(self.data)
        return True

    def withdraw(self, amount: float, note: str = "") -> bool:
        if not self.current_account:
            raise AccountNotFound("No hay cuenta activa")
        try:
            amount = float(amount)
        except Exception:
            raise InvalidAmount("Monto inválido")
        if amount <= 0:
            raise InvalidAmount("El monto debe ser mayor a 0")
        if amount > self.get_balance():
            raise InsufficientFunds("Fondos insuficientes")
        self.current_account["balance"] = round(self.get_balance() - amount, 2)
        self.current_account.setdefault("history", []).append({
            "type": "withdraw",
            "amount": amount,
            "date": now_str(),
            "note": note
        })
        save_data(self.data)
        return True

    def get_history(self, limit: int = 50):
        if not self.current_account:
            return []
        return list(reversed(self.current_account.get("history", [])))[:limit]

    def change_pin(self, old_pin: str, new_pin: str) -> bool:
        if not self.current_account:
            raise AccountNotFound("No hay cuenta activa")
        if self.current_account.get("pin_hash") != hash_pin(old_pin):
            raise AuthenticationError("PIN actual incorrecto")
        self.current_account["pin_hash"] = hash_pin(new_pin)
        save_data(self.data)
        return True

    def transfer(self, to_account_id: str, amount: float, note: str = "") -> bool:
        if not self.current_account:
            raise AccountNotFound("No hay cuenta activa")
        if not to_account_id:
            raise AccountNotFound("Cuenta destino requerida")
        try:
            amount = float(amount)
        except Exception:
            raise InvalidAmount("Monto inválido")
        if amount <= 0:
            raise InvalidAmount("El monto debe ser mayor a 0")
        if amount > self.get_balance():
            raise InsufficientFunds("Fondos insuficientes")
        to_acc = self.find_account(to_account_id)
        if not to_acc:
            raise AccountNotFound("Cuenta destino no encontrada")
        # realizar transferencia
        self.current_account["balance"] = round(self.get_balance() - amount, 2)
        to_acc["balance"] = round(float(to_acc.get("balance", 0.0)) + amount, 2)
        self.current_account.setdefault("history", []).append({
            "type": "transfer_out",
            "amount": amount,
            "date": now_str(),
            "note": f"To {to_account_id} - {note}"
        })
        to_acc.setdefault("history", []).append({
            "type": "transfer_in",
            "amount": amount,
            "date": now_str(),
            "note": f"From {self.current_account.get('account_id')} - {note}"
        })
        save_data(self.data)
        return True
