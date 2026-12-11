# Information Retrieval Project - load_jobs.py

# Imports
import numpy as np
from jobspy import scrape_jobs

def retrieve_jobs(sites="indeed", term="data analyst", results=5):
    jobs = scrape_jobs(
        site_name=sites,
        search_term=term,
        location="New York, NY",
        results_wanted=results,
        hours_old=144,
        fetch_description=True
    )

    jobs_w_desc = jobs[jobs['description'].isna() == False]
    return jobs_w_desc