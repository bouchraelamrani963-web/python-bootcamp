import csv

rijen = [
    {"naam": "pen", "aantal": 5},
    {"naam": "Schrift", "aantal": 2},
    {"naam": "Laptop", "aantal": 3},
]

with open("export.csv", "w", newline="", encoding="utf-8") as f:
    schrijver = csv.DictWriter(f, fieldnames=["naam", "aantal"])
    schrijver.writeheader()
    schrijver.writerows(rijen)