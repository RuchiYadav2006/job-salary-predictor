"""
scraper/naukri_scraper.py

CLI tool to scrape live job listings from Naukri.com. Run locally with
internet access — NOT runnable inside AI sandboxes (no network access there).

    python scraper/naukri_scraper.py --query "data scientist" --pages 5

Outputs to data/scraped_jobs.csv in append mode (running the same query
twice will create duplicate rows — dedup after loading with
df.drop_duplicates(subset=["job_title", "company", "location"])).

⚠️ STATUS: Not yet validated against the live site. The CSS selectors below
are illustrative placeholders. Before relying on this script:
  1. Open a Naukri search results page in a browser
  2. Right-click a job card -> Inspect
  3. Compare against / update the selectors in parse_listing() below
This is intentionally lower priority than the core ML pipeline — see the
project plan. Treat it as a stretch task once Days 1-5 are done.
"""

import argparse
import csv
import os
import random
import time

import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    )
}

BASE_URL = "https://www.naukri.com/{query}-jobs-{page}"
OUTPUT_PATH = "data/scraped_jobs.csv"
FIELDNAMES = ["job_title", "company", "location", "experience_text", "salary_text", "skills"]


def parse_listing(html: str) -> list[dict]:
    """
    TODO (validate against live site first): Parse one search-results page
    and return a list of dicts with keys matching FIELDNAMES.

    Placeholder selectors (UNVALIDATED — update after inspecting real HTML):
        job cards:    soup.select("article.jobTuple")
        job title:    card.select_one("a.title")
        company:      card.select_one("a.subTitle")
        location:     card.select_one("span.locWdth")
        experience:   card.select_one("span.expwdth")
        salary:       card.select_one("span.sal")
        skills:       card.select_one("ul.tags") -> join li text with ", "

    If any selector returns None for most cards, the HTML structure has
    likely changed — re-inspect.
    """
    soup = BeautifulSoup(html, "html.parser")
    listings = []
    # TODO: implement using the selectors above (or their corrected versions)
    return listings


def scrape(query: str, pages: int):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    file_exists = os.path.isfile(OUTPUT_PATH)

    with open(OUTPUT_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()

        for page in range(1, pages + 1):
            url = BASE_URL.format(query=query.replace(" ", "-"), page=page)
            print(f"Fetching {url}")
            resp = requests.get(url, headers=HEADERS, timeout=10)

            if resp.status_code != 200:
                print(f"  Got status {resp.status_code}, skipping page")
                continue

            rows = parse_listing(resp.text)
            print(f"  Parsed {len(rows)} listings")
            for row in rows:
                writer.writerow(row)

            # Be polite — do not remove this delay, Naukri may rate-limit/block otherwise
            time.sleep(random.uniform(2, 4))

    print(f"Done. Output written to {OUTPUT_PATH}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scrape Naukri.com job listings")
    parser.add_argument("--query", required=True, help='Search query, e.g. "data scientist"')
    parser.add_argument("--pages", type=int, default=1, help="Number of pages to scrape")
    args = parser.parse_args()
    scrape(args.query, args.pages)
