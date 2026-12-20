import json
from pathlib import Path

ADMINS_FILE = Path("admins.json")
STOCK_FILE = Path("stock.json")

def load_json(filepath: Path) -> tuple[dict, bool]:
    if not filepath.exists():
        return {}, True

    try:
        with filepath.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            print(f"Error: '{filepath}' has an unexpected format.")
            return {}, False
        return data, True
    except json.JSONDecodeError:
        print(f"Error: '{filepath}' contains invalid JSON.")
        return {}, False
    except (PermissionError, OSError) as err:
        print(f"Error: Unable to read '{filepath}': {err}")
        return {}, False

def save_json(filepath: Path, data: dict) -> bool:
    try:
        with filepath.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    except (PermissionError, OSError) as err:
        print(f"Error: Unable to write to '{filepath}': {err}")
        return False