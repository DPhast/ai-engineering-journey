import csv
from pathlib import Path
csv_path = Path(__file__).parent /"students.csv"
header = ["name", "hours", "score"]
with open(csv_path, "w", newline="" , encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=header)
    writer.writeheader()
    writer.writerow({"name": "An", "hours": 4, "score": 8.5})
    writer.writerow({"name": "Bob", "hours": 3, "score": "abc"})
    writer.writerow({"name": "Minh", "hours": 2, "score": None})
    writer.writerow({"name": "Lan", "hours": 5, "score": 9.0})


with open(csv_path, "r",newline="" ,encoding="utf-8") as f:
    data = list(csv.DictReader(f))

scores = []

for row_num, row in enumerate(data, start=2):
        try:
            score = float(row["score"])
            scores.append(score)
        except ValueError:
            print(f"bo qua dong {row_num}, {row['name']} : {row['score']}")

print(f"Trung binh: {sum(scores)/len(scores)}, So diem hop le: {len(scores)}")


    
