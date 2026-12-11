# Information Retrieval Project - load_jobs.py

# Imports
import json
import pandas as pd
from jobspy import scrape_jobs
from urllib.request import urlopen

# Getting user location (for default if not specified or unsure)
with urlopen("https://ipinfo.io", timeout=10) as response:
    data = json.load(response)

# Constants
DEFAULT_LOC = f"{data.get("city")}, {data.get("region")}"
HOURS_OLD = 168
MIN_DESCRIPTION = 100

def retrieve_jobs(sites, term, results=10, loc=DEFAULT_LOC) -> pd.DataFrame:

    # Performing the job scrape
    jobs = scrape_jobs(
        site_name=[s.lower() for s in sites],
        search_term=term,
        location=loc,
        results_wanted=results,
        hours_old=HOURS_OLD,
        description_format="plain",
        fetch_description=True
    )

    # Checking if no jobs were returned (empty) or no descriptions found
    if jobs.empty or 'description' not in jobs.columns:
        empty = pd.DataFrame(columns=jobs.columns)
        empty.attrs = dict(jobs.attrs)
        return empty

    # Removing duplicate job listings across multiple sites and clearing errors
    errors = dict(jobs.attrs)
    jobs = jobs[jobs['description'].fillna('').str.len() >= MIN_DESCRIPTION]
    jobs = jobs.drop_duplicates(subset=['title', 'company', 'location']).reset_index(drop=True)
    jobs.attrs = errors

    return jobs