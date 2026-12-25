from pathlib import Path
study_path = Path(__file__).parent / "study_log.txt"

study_log = {"Day la ghi chu hoc tap"}

with open (study_path, "a", newline="", encoding="utf-8") as f:
    f.write("Day 05: Hoc doc/ghi file text, CSV, JSON va try/except\n")

with open (study_path, "r", encoding="utf-8") as f:
    for idx, line in enumerate(f, start=1):
        print(f"{idx}.{line.strip()}")
