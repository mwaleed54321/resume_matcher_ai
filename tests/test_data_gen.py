import json
from pathlib import Path
import subprocess
import sys
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "synthetic"


def read_jsonl(filename):
    with open(DATA_DIR / filename, encoding="utf-8") as file:
        return [json.loads(line) for line in file]


def test_candidate_count():
    candidates = read_jsonl("candidates.jsonl")
    assert len(candidates) == 300


def test_job_count():
    jobs = read_jsonl("jobs.jsonl")
    assert len(jobs) == 60


def test_application_count():
    applications = read_jsonl("applications.jsonl")
    assert len(applications) == 1200


def test_application_shortlisted_values():
    applications = read_jsonl("applications.jsonl")

    for application in applications:
        assert application["shortlisted"] in [0, 1]

def test_data_reproducibility():
    generator = BASE_DIR / "src" / "matcher" / "data_gen.py"

    files = [
        "candidates.jsonl",
        "jobs.jsonl",
        "applications.jsonl"
    ]

    first_run = {
        name: (DATA_DIR / name).read_bytes()
        for name in files
    }

    subprocess.run([sys.executable, str(generator)], check=True)

    second_run = {
        name: (DATA_DIR / name).read_bytes()
        for name in files
    }

    assert first_run == second_run