# create_db.py
from data_store import save_data
from utils import hash_pin, now_str
import os

def create_sample_db():
    base_path = os.path.dirname(__file__)
    sample = {
        "accounts": [
            {
                "account_id": "1001",
                "name": "Estrella Ortega",
                "pin_hash": hash_pin("1234"),
                "balance": 1500.50,
                "history": [
                    {"type": "deposit", "amount": 1500.50, "date": now_str(), "note": "Inicial"}
                ]
            },
            {
                "account_id": "1002",
                "name": "Alderir Portugal",
                "pin_hash": hash_pin("0000"),
                "balance": 200.00,
                "history": []
            }
        ]
    }
    save_data(sample)
    print("accounts.json generado con cuentas de ejemplo.")

if __name__ == "__main__":
    create_sample_db()
