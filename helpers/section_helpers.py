# Information Retrieval Project - section_helpers.py

"""
Holds the helper functions for job_matcher.py
Mostly the matching algorithm and showcasing the results
"""

# Imports
from bm25_utils import extract_pdf, load_jobs, feature_extract, matcher

# Constants
MULTIPLIER = 2

# Matching Function
def run_match(upload, job_sites, number_jobs, hours_old, title_override=""):
    # Extract text from resume upload
    text = extract_pdf.read_pdf(upload)
    if not text.strip():
        raise ValueError("Nothing could have been read. Please download PDF directly through service (e.g. Google Docs, MS Word")

    # Creating an extraction profile from text
    extract_profile = feature_extract.extract_profile(text)
    term = title_override.strip() or extract_profile['latest_job_title']
    if not term:
        raise ValueError("No job title was found from the resume. Please type desired title in 'job title' box.")
    if title_override.strip():
        extract_profile = {**extract_profile, "latest_job_title": term}

    # Retrieving all jobs from load_jobs
    jobs = load_jobs.retrieve_jobs(job_sites, term, hours=hours_old, results=number_jobs * MULTIPLIER)
    scrape_errors = jobs.attrs.get("errors", {})
    if jobs.empty:
        detail = f"Scraper Errors: {scrape_errors}" if scrape_errors else ""
        raise ValueError(f"No job postings with available descriptions found for '{term}'.{detail}")

    # Tokenizing query
    query_tokens = matcher.build_query_tokens(extract_profile, text)
    results, corpus_size = matcher.rank_jobs(jobs, query_tokens, top_k=number_jobs)

    return {
        "text": text,
        "term": term,
        "auto_detected": not title_override.strip(),
        "profile": extract_profile,
        "query_tokens": query_tokens,
        "results": results,
        "corpus_size": corpus_size,
        "scrape_errors": scrape_errors,
    }