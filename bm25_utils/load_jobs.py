# Information Retrieval Project - load_jobs.py

"""
Calls the python-jobspy function to scrape the job sites for us.
Sometimes results in errors (e.g. proxy with LinkedIn) so not always reliable retrieving.
"""

# Imports
import json
from functools import lru_cache
import pandas as pd
from jobspy import scrape_jobs
from urllib.request import urlopen

# Constants (DEFAULT_LOC & HOURS_OLD used during testing)
DEFAULT_LOC = "New York, NY"
HOURS_OLD = 168
MIN_DESCRIPTION = 100

# Automatically gets the user's location via ipinfo.io
# Retrieves just the city and state to be used within retrieve_jobs function
@lru_cache(maxsize=1)
def detect_location() -> str:
    try:
        with urlopen("https://ipinfo.io", timeout=5) as response:
            info = json.load(response)
        if info.get("country") == "US" and info.get("city") and info.get("region"):
            return f"{info['city']}, {info['region']}"
    except Exception:
        pass
    return DEFAULT_LOC

# Retrieve Jobs Function
def retrieve_jobs(sites, term, hours, results=10, loc=None) -> pd.DataFrame:
    loc = loc or detect_location()
    try:
        # Tries to scrape jobs based on the sites the user input from the frontend
        jobs = scrape_jobs(
            site_name=[s.lower() for s in sites],
            search_term=term,
            location=loc,
            results_wanted=results,
            hours_old=hours,
            fetch_description=True,
        )
    except Exception as err:
        raise RuntimeError(f"jobspy scrape failed ({type(err).__name__}): {err}") from err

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