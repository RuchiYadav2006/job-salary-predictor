"""
generate_sample_data.py

One-time script to generate a synthetic dataset of Indian job postings,
mirroring the rough structure of real Naukri.com listings.

Run once to produce data/jobs.csv:
    python data/generate_sample_data.py

You generally won't need to re-run this unless you want to change the
size or distribution of the synthetic data.
"""

import random
import numpy as np
import pandas as pd

# Reproducibility — keep this seed consistent with train_model.py's random_state
RANDOM_SEED = 42
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

N_ROWS = 1800

JOB_TITLES = [
    "QA Engineer", "Data Analyst", "ML Engineer", "Frontend Dev",
    "Data Engineer", "Full Stack Dev", "Data Scientist", "Software Engineer",
    "Business Analyst", "Backend Dev", "DevOps Engineer", "Product Manager",
]

LOCATIONS = [
    "Hyderabad", "Bangalore", "Lucknow", "Mumbai",
    "Delhi NCR", "Pune", "Chennai", "Remote",
]

COMPANY_SIZES = ["Startup (1-50)", "Mid-size (51-500)", "Large (500-5000)", "Enterprise (5000+)"]

# TODO (Day 1): Build a skills pool per job title so e.g. "ML Engineer" rows
# get skills like "Python, TensorFlow, scikit-learn" rather than random skills
# from every domain. A dict of {job_title: [skill_list]} sampled with
# random.sample() works well. This realism matters because it's the TF-IDF
# input — random unrelated skills per row would make the TF-IDF features
# nearly meaningless.
SKILLS_POOL = {
    # "ML Engineer": ["Python", "TensorFlow", "PyTorch", "scikit-learn", "Docker", "AWS"],
    # ... fill in for all 12 job titles
}

# TODO (Day 1): Define a base salary per job title (the "anchor" LPA for
# 0 years experience at a mid-size company in a tier-2 city), e.g.:
# BASE_SALARY = {"Software Engineer": 6.0, "Data Scientist": 8.0, "Product Manager": 10.0, ...}
BASE_SALARY = {}

# TODO (Day 1): Define multipliers for location (e.g. Bangalore/Mumbai pay more
# than Lucknow), company size (Enterprise pays more than Startup), and a
# per-year experience bump. Then combine them with some Gaussian noise so the
# data isn't perfectly deterministic (real-world data never is, and a model
# trained on noiseless data will look artificially perfect).
LOCATION_MULTIPLIER = {}
SIZE_MULTIPLIER = {}


def generate_row():
    """
    TODO (Day 1): Generate a single synthetic row as a dict with keys:
    job_title, location, company_size, experience_years, required_skills, salary_lpa

    Suggested approach:
    1. Randomly pick job_title, location, company_size
    2. Sample experience_years from e.g. np.random.exponential or uniform(0, 20)
    3. Look up base salary for job_title, apply location/size multipliers,
       add experience_years * some_factor, add np.random.normal noise
    4. Clip salary to a sane range (e.g. 3 to 30 LPA) to match documented stats
    5. Sample 3-6 skills from SKILLS_POOL[job_title], join with ", "
    """
    raise NotImplementedError("Fill this in on Day 1 — see TODOs above")


def main():
    rows = [generate_row() for _ in range(N_ROWS)]
    df = pd.DataFrame(rows)

    # TODO (Day 1): Sanity print before saving — check df.describe() for
    # salary_lpa and df['job_title'].value_counts() to confirm the
    # distribution looks reasonable (matches the documented stats: min ~3.1,
    # max ~29.6, mean ~11.51).
    print(df.describe())
    print(df["job_title"].value_counts())

    df.to_csv("data/jobs.csv", index=False)
    print(f"Saved {len(df)} rows to data/jobs.csv")


if __name__ == "__main__":
    main()
