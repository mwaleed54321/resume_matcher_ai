import random
import json
from pathlib import Path
from datetime import date, timedelta


random.seed(42)


cities = ["Peshawar", "Islamabad", "Lahore", "Karachi", "Multan"]

skills = [
    "Python", "python ", "Java", "C++",
    "Node.js", "NodeJS", "SQL", "Machine Learning",
    "Data Analysis", "HTML", "CSS", "JavaScript"
]

job_titles = [
    "Python Developer",
    "AI Engineer",
    "Data Analyst",
    "Machine Learning Engineer",
    "Web Developer"
]


def generate_candidates():
    candidates = []

    for i in range(1, 301):
        candidate_skills = random.sample(
            skills, random.randint(1, 5)
        )

        experience = random.randint(0, 8)

        candidate = {
            "candidate_id": i,
            "city": random.choice(cities),
            "years_exp": experience,
            "raw_skills": candidate_skills,
            "resume_text": (
                f"Candidate {i} has {experience} years "
                f"of experience and skills in "
                f"{', '.join(candidate_skills)}"
            )
        }

        candidates.append(candidate)

    return candidates


def generate_jobs():
    jobs = []

    for i in range(1, 61):
        required = random.sample(skills, 3)
        preferred = random.sample(skills, 2)

        job = {
            "job_id": i,
            "title": random.choice(job_titles),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": (
                date(2026, 1, 1) +
                timedelta(days=random.randint(0, 120))
            ).isoformat()
        }

        jobs.append(job)

    return jobs


def generate_applications(jobs):
    applications = []

    all_pairs = [
        (candidate_id, job["job_id"])
        for candidate_id in range(1, 301)
        for job in jobs
    ]

    selected_pairs = random.sample(all_pairs, 1200)

    for candidate_id, job_id in selected_pairs:
        job = jobs[job_id - 1]

        start_date = date.fromisoformat(job["created_at"])
        end_date = date(2026, 6, 30)

        days_available = (end_date - start_date).days

        applied_date = start_date + timedelta(
            days=random.randint(0, days_available)
        )

        application = {
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": applied_date.isoformat(),
            "shortlisted": random.randint(0, 1)
        }

        applications.append(application)

    return applications


def save_jsonl(filename, records):
    with open(filename, "w", encoding="utf-8", newline="\n") as file:
        for record in records:
            file.write(
                json.dumps(record, sort_keys=True) + "\n"
            )


def main():
    project_root = Path(__file__).resolve().parents[2]
    output_dir = project_root / "data" / "synthetic"
    output_dir.mkdir(parents=True, exist_ok=True)

    candidates = generate_candidates()
    jobs = generate_jobs()
    applications = generate_applications(jobs)

    save_jsonl(output_dir / "candidates.jsonl", candidates)
    save_jsonl(output_dir / "jobs.jsonl", jobs)
    save_jsonl(output_dir / "applications.jsonl", applications)

    print("Data generated successfully!")
    print("Candidates:", len(candidates))
    print("Jobs:", len(jobs))
    print("Applications:", len(applications))


if __name__ == "__main__":
    main()