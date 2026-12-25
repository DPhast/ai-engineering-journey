import json
from pathlib import Path
BASE_DIR = Path(__file__).parent
config_path = BASE_DIR / "config.json"

config = {"model": "linear", "learning_rate": 0.01, "epochs": 10}

with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)

with open(config_path, "r", encoding="utf-8",) as f:
    loaded = json.load(f)

for key, value in loaded.items():
    print(f"Key: {key}, value {value}")