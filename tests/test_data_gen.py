import json
from pathlib import Path

def test_generated_files_exist():
    data_dir = Path("data/synthetic")

    assert (data_dir / "candidates.jsonl").exists()
    assert (data_dir / "jobs.jsonl").exists()
    assert (data_dir / "applications.jsonl").exists()


def test_generated_data_counts():
    data_dir = Path("data/synthetic")

    candidates = (data_dir / "candidates.jsonl").read_text().splitlines()
    jobs = (data_dir / "jobs.jsonl").read_text().splitlines()
    applications = (data_dir / "applications.jsonl").read_text().splitlines()

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200


def test_generated_data_is_valid_json():
    data_dir = Path("data/synthetic")

    for filename in [
        "candidates.jsonl",
        "jobs.jsonl",
        "applications.jsonl"
    ]:
        with (data_dir / filename).open(encoding="utf-8") as file:
            for line in file:
                json.loads(line)