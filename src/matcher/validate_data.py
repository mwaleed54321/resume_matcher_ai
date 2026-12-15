import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "synthetic"

files = [
    "candidates.jsonl",
    "jobs.jsonl",
    "applications.jsonl"
]

for filename in files:
    path = DATA_DIR / filename

    count = 0

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            json.loads(line)
            count += 1

    print(filename, ":", count, "valid records")

print("All data validated successfully!")