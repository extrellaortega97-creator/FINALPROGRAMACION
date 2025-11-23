# utils.py
import hashlib
from datetime import datetime

def hash_pin(pin: str) -> str:
    if pin is None:
        return ""
    return hashlib.sha256(pin.encode()).hexdigest()

def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def format_currency(amount: float) -> str:
    try:
        a = float(amount)
    except Exception:
        a = 0.0
    return f"S/ {a:.2f}"
