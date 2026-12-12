# Information Retrieval Project - feature_extract.py

# Imports
import re
import spacy
import unicodedata
from spacy import displacy
from datetime import date
from functools import lru_cache
from collections import Counter
from . import constants as const

# Constants
MAX_LEN = 50000

# Private Functions
def _alias_variants(nlp, alias) -> set:
    variants = set()
    for form in {alias, alias.upper(), alias.title()}:
        tokens = [t.lower_ for t in nlp.make_doc(f"{form} x") if not t.is_space]
        variants.add(tuple(tokens[:-1]))
    return variants

def _build_patterns(nlp) -> list:
    lexicons = [
        ("SKILL", {c: a for domain in const.SKILLS.values() for c, a in domain.items()}),
        ("CERT", const.CERTS),
        ("DEGREE", const.DEGREES),
        ("JOB_TITLE", const.JOB_TITLES),
    ]
    patterns = []
    seen = set()
    for label, lexicon in lexicons:
        for canonical, aliases in lexicon.items():
            for alias in {canonical, *aliases}:
                for toks in _alias_variants(nlp, alias):
                    if not toks or (label, canonical, toks) in seen:
                        continue
                    seen.add((label, canonical, toks))
                    patterns.append({
                        "label": label,
                        "pattern": [{"LOWER": t} for t in toks],
                        "id": canonical,  # -> ent.ent_id_ = canonical name
                    })
    return patterns

# Prepping for the Entity Extraction
@lru_cache(maxsize=1)   # build the pipeline once, not once per document
def get_nlp():
    nlp = spacy.blank("en")
    ruler = nlp.add_pipe("entity_ruler", config={"overwrite_ents": True})
    ruler.add_patterns(_build_patterns(nlp))
    return nlp

def ner_preparation(text: str) -> str:
    t = unicodedata.normalize("NFKC", text)
    t = const.EMOJI_RE.sub(" ", t)
    t = const.URL_RE.sub(" ", t)
    t = const.EMAIL_RE.sub(" ", t)
    t = const.PHONE_RE.sub(" ", t)
    return re.sub(r"\s+", " ", t).strip()[:MAX_LEN]

def analyze_text(text: str):
    return get_nlp()(ner_preparation(text))

# Extracting Work Experience
def year_of(token: str) -> int:
    token = token.lower()
    if re.search(r"present|current|now", token):
        return 9999
    m = re.search(r"(\d{4})", token)
    return int(m.group(0)) if m else 0

def extract_experience_content(doc) -> list:
    titles = [e for e in doc.ents if e.label_ == "JOB_TITLE"]
    records, seen = [], set()

    for period in const.DATE_RANGE_RE.finditer(doc.text):
        preceding = [e for e in titles if 0 <= period.start() - e.end_char <= 180]
        following = [e for e in titles if 0 <= e.start_char - period.end() <= 180]
        if preceding and following:
            before = max(preceding, key=lambda e: e.end_char)
            after = min(following, key=lambda e: e.start_char)
            gap_before = period.start() - before.end_char
            gap_after = after.start_char - period.end()
            title = before if gap_before <= gap_after + 25 else after
        elif preceding:
            title = max(preceding, key=lambda e: e.end_char)
        elif following:
            title = min(following, key=lambda e: e.start_char)
        else:
            continue

        record = {
            "job_title": title.ent_id_ or title.text,
            "date_range": period.group(0),
            "start_year": year_of(period.group(1)),
            "end_year": year_of(period.group(2)),
        }
        key = (record['job_title'], record['date_range'].lower())
        if key not in seen:
            seen.add(key)
            records.append(record)
    return records

def years_of_experience(records: list):
    this_year = date.today().year
    years = []
    for r in records:
        end = this_year if r["end_year"] == 9999 else r["end_year"]
        years += [r["start_year"], end]
    years = [y for y in years if y]
    return max(years) - min(years) if years else None

def retrieve_latest_title(records: list, title_counts: Counter):
    if records:
        return max(records, key=lambda r: (r["end_year"], r["start_year"]))["job_title"]
    if title_counts:
        return title_counts.most_common(1)[0][0]
    return None

# Getting the Profile and Terms of the Resume
def extract_profile(text: str) -> dict:
    doc = analyze_text(text)

    skills = Counter(e.ent_id_ for e in doc.ents if e.label_ == "SKILL")
    certs = sorted({e.ent_id_ for e in doc.ents if e.label_ == "CERT"})
    degrees = sorted({e.ent_id_ for e in doc.ents if e.label_ == "DEGREE"})
    title_counts = Counter(e.ent_id_ or e.text for e in doc.ents if e.label_ == "JOB_TITLE")
    experience = extract_experience_content(doc)

    return {
        "latest_job_title": retrieve_latest_title(experience, title_counts),
        "all_job_titles": [t for t, _ in title_counts.most_common()],
        "experience": experience,
        "years_experience": years_of_experience(experience),
        "skills": [s for s, _ in skills.most_common()],
        "certifications": certs,
        "degrees": degrees,
    }

def entity_terms(text: str) -> list:
    seen, out = set(), []
    for e in analyze_text(text).ents:
        if e.label_ in const.ENTITY_LABELS:
            name = e.ent_id_ or e.text
            if name not in seen:
                seen.add(name)
                out.append(name)
    return out