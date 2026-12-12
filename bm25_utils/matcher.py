# Information Retrieval Project - matcher.py

# Imports
import pandas as pd
from . import feature_extract
from . import constants as const
from .bm25_class import BM25
from .tokenize_text import tokenize_filter

# Constants
RESULT_COLS = ["rank", "score", "title", "company", "location", "site", "matched_terms", "url"]

def build_query_tokens(profile: dict, resume_text: str = "", include_skills: bool = True) -> list:
    latest = profile.get("latest_job_title")
    terms = []

    if latest:
        terms += [latest] * (1 + const.LATEST_TITLE_BOOST)
    terms += [t for t in profile.get("all_job_titles", []) if t != latest]
    if include_skills:
        terms += profile.get("skills", [])
    terms += profile.get("certifications", []) * const.CERT_WEIGHT
    terms += profile.get("degrees", [])

    tokens = tokenize_filter(" ".join(terms))
    # No tokens -> use full resume instead
    if not tokens and resume_text:
        tokens = tokenize_filter(resume_text)
    return tokens

def document_tokens(text: str) -> list:
    tokens = tokenize_filter(text)
    present = set(tokens)
    for name in feature_extract.entity_terms(text):
        canonical = tokenize_filter(name)
        if canonical and not set(canonical) <= present:
            tokens.extend(canonical)
            present.update(canonical)
    return tokens

def _text(value) -> str:
    return "" if pd.isna(value) else str(value)

def rank_jobs(jobs: pd.DataFrame, query_tokens: list, top_k: int = 10):
    empty = pd.DataFrame(columns=RESULT_COLS)
    if jobs is None or jobs.empty or not query_tokens:
        return empty, 0

    docs = [document_tokens(d) for d in jobs['description']]
    keep = [i for i, d in enumerate(docs) if d]
    if not keep:
        return empty, 0
    docs = [docs[i] for i in keep]
    jobs = jobs.iloc[keep].reset_index(drop=True)

    bm25 = BM25(docs)
    query_terms = set(query_tokens)

    rows = []
    # Pass the token list, not a set: repeated terms (latest title, certs) carry extra weight
    for rank, (idx, score) in enumerate(bm25.rank(query_tokens, top_k=top_k), start=1):
        job = jobs.iloc[idx]
        matched = sorted(query_terms & set(docs[idx]), key=lambda t: -bm25.inverse_doc_freq[t])
        rows.append({
            "rank": rank,
            "score": round(score, 2),
            "title": _text(job["title"]),
            "company": _text(job["company"]),
            "location": _text(job["location"]),
            "site": _text(job["site"]),
            "matched_terms": ", ".join(matched),
            "url": _text(job.get("job_url")),
        })

    return pd.DataFrame(rows, columns=RESULT_COLS), len(docs)