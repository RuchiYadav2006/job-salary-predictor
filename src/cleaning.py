"""
src/cleaning.py

Three public functions used by both train_model.py and (indirectly,
via the trained pipeline) app.py:

    parse_salary_to_lpa(value)      -> float | None
    parse_experience_to_years(value) -> float | None
    load_and_clean(path)            -> pd.DataFrame

Handles BOTH:
  - the synthetic dataset (already-clean salary_lpa / experience_years columns)
  - real scraped data (messy salary_text / experience_text strings)

Python 3.10+ required for the `float | None` union syntax below.
If you're on 3.9, add `from __future__ import annotations` at the top,
or replace `float | None` with `Optional[float]` from typing.
"""

import re
import pandas as pd

MIN_VALID_SALARY_LPA = 1.5
MAX_VALID_SALARY_LPA = 100.0
MIN_VALID_EXPERIENCE_YEARS = 0.0
MAX_VALID_EXPERIENCE_YEARS = 30.0


def parse_salary_to_lpa(value: str | float) -> float | None:
    """
    Convert a messy salary string to a float LPA value.

    Examples to handle (write test cases for these on Day 2):
        "5-8 Lacs PA"      -> 6.5   (average of range)
        "12 LPA"           -> 12.0
        "Not Disclosed"    -> None
        "₹5,00,000 - ₹8,00,000 PA"  -> 6.5  (convert rupees to lakhs: /100000)
        6.5 (already a float, from synthetic data) -> 6.5

    TODO (Day 2):
    1. If value is already numeric (int/float, or a string that's just a number),
       return float(value) directly — this handles the synthetic dataset's
       already-clean salary_lpa column.
    2. If value is a string containing "not disclosed" (case-insensitive) or
       similar placeholder text, return None.
    3. Use a regex to extract numbers from strings like "5-8 Lacs PA".
       Suggested pattern: r'(\\d+(?:\\.\\d+)?)' to find all numbers, then:
       - if exactly one number found, e.g. "12 LPA" -> use it directly
       - if two numbers found (a range), e.g. "5-8 Lacs" -> average them
    4. Watch for unit differences: "Lacs"/"Lakhs"/"LPA" all mean the same
       unit you want to return. If you ever see raw rupee amounts like
       "₹5,00,000", strip commas/₹ and divide by 100,000 to convert to LPA.
    5. Return None for anything you can't confidently parse — better to drop
       a row in load_and_clean() than silently insert a wrong number.
    """
    raise NotImplementedError("Fill this in on Day 2")


def parse_experience_to_years(value: str | float) -> float | None:
    """
    Convert a messy experience string to a float years value.

    Examples to handle:
        "3-5 yrs"      -> 4.0   (average of range)
        "5+ years"     -> 5.0
        "Fresher"      -> 0.0
        2.5 (already numeric, from synthetic data) -> 2.5

    TODO (Day 2):
    1. If value is already numeric, return float(value) directly.
    2. If value is a string containing "fresher" (case-insensitive), return 0.0.
    3. Regex out numbers similarly to parse_salary_to_lpa — handle ranges
       ("3-5 yrs" -> average) and "X+" patterns ("5+ years" -> 5.0).
    4. Return None if unparseable.
    """
    raise NotImplementedError("Fill this in on Day 2")


def load_and_clean(path: str) -> pd.DataFrame:
    """
    Load a CSV (synthetic or real-scraped format) and return a clean DataFrame
    with columns: job_title, location, company_size, experience_years,
    required_skills, salary_lpa

    TODO (Day 2):
    1. df = pd.read_csv(path)
    2. Detect format: if 'salary_text' column exists, it's real scraped data —
       apply parse_salary_to_lpa to create salary_lpa, and similarly
       parse_experience_to_years for experience_text -> experience_years.
       If 'salary_lpa' and 'experience_years' already exist as columns,
       it's the synthetic format — optionally still run them through the
       parsers (they should pass through unchanged) for one code path.
    3. Drop rows where salary_lpa or experience_years parsed to None
       (e.g. df = df.dropna(subset=['salary_lpa', 'experience_years'])).
    4. Remove outliers per the documented rules:
       - salary_lpa < MIN_VALID_SALARY_LPA or > MAX_VALID_SALARY_LPA -> drop
       - experience_years < MIN_VALID_EXPERIENCE_YEARS or > MAX_VALID_EXPERIENCE_YEARS -> drop
    5. Return the cleaned DataFrame with a reset index
       (df.reset_index(drop=True)).

    Print how many rows were dropped at each step — useful for sanity
    checking when you later run this on real scraped data, where you'd
    expect a higher drop rate than on the synthetic data.
    """
    raise NotImplementedError("Fill this in on Day 2")


if __name__ == "__main__":
    # TODO (Day 2): quick manual smoke test once functions are implemented:
    # print(parse_salary_to_lpa("5-8 Lacs PA"))      # expect 6.5
    # print(parse_salary_to_lpa("Not Disclosed"))     # expect None
    # print(parse_experience_to_years("3-5 yrs"))     # expect 4.0
    # print(parse_experience_to_years("Fresher"))     # expect 0.0
    # df = load_and_clean("data/jobs.csv")
    # print(df.shape)
    # print(df.head())
    pass
