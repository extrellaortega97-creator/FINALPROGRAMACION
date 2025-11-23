# data_store.py
import json
import os
from typing import Dict, Any

DB_FILENAME = "accounts.json"

def get_db_path() -> str:
    # Ensure path is the same folder where this file lives
    base = os.path.dirname(__file__)
    return os.path.join(base, DB_FILENAME)

def load_data() -> Dict[str, Any]:
    path = get_db_path()
    if not os.path.exists(path):
        # Auto-repair: create minimal structure
        data = {"accounts": []}
        save_data(data)
        return data
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        # If JSON is corrupted, backup and create a fresh structure
        backup = path + ".bak"
        try:
            os.rename(path, backup)
        except Exception:
            pass
        data = {"accounts": []}
        save_data(data)
        return data

def save_data(data: Dict[str, Any]) -> None:
    path = get_db_path()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
