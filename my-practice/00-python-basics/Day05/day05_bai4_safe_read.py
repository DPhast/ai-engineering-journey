import json
from pathlib import Path

def load_json_safe(path: Path) -> dict | None:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Khong tim thay file: {path.name}")
        return None
    except json.JSONDecodeError:
        print(f"File JSON bi hong dinh dang: {path.name}")
        return None

broken_json = Path(__file__).parent / "broken.json"

with open(broken_json, "w", encoding="utf-8") as f:
    f.write("Loi")

BASE_DIR = Path(__file__).parent

print("test 1 :", load_json_safe(BASE_DIR / "config.json"))

print("Test 2:", load_json_safe(BASE_DIR / "broken.json"))

print("Test 3:", load_json_safe(BASE_DIR / "khong_ton_tai.json"))