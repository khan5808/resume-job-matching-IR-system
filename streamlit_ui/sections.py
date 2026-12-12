# Information Retrieval Project - sections.py

# Imports
import streamlit as st
from bm25_utils import extract_pdf, load_jobs, feature_extract, matcher

# Page Configurations
def page_configurations():
    st.set_page_config(
        page_title="Information Retrieval Project",
        page_icon="📄",
        layout="wide"
    )

    st.title("Information Retrieval Project: Resume to Job Matching System")
    st.markdown("**GROUP:** Zeeshan Khan, Sameer Ramkissoon")
    st.markdown("**CLASS:** CSCI-626 Information Retrieval M01")
    st.markdown("**PROFESSOR:** Houwei Cao")
    st.divider()

# About & Features Section
def about_features():
    with st.container():
        st.header("About")
        st.write("""
            This project aims to improve job hunting capabilities by matching user resumes to real-world, frequent job listings.
            By scraping job board content from sites like Indeed and LinkedIn, we develop a corpus that is compared to the user's resume content.
            It helps emphasize the importance of skills given the job market and how a user can improve their resume.
        """)
        st.header("Features")
        st.divider()

# Performing matching pipeline
def run_match(upload, job_sites, number_jobs, hours_old, title_override=""):
    text = extract_pdf.read_pdf(upload)
    if not text.strip():
        raise ValueError("Nothing could have been read, might be a scanned image.")

    profile = feature_extract.extract_profile(text)

    term = title_override.strip() or profile['latest_job_title']
    if not term:
        raise ValueError("No job title could be found from resume. Type one into 'job title' box")
    if title_override.strip():
        profile = {**profile, "latest_job_title": term}

    jobs = load_jobs.retrieve_jobs(job_sites, term, hours_old, results=number_jobs)
    scrape_errors = jobs.attrs.get("errors", {})
    if jobs.empty:
        detail = f" Scraper errors: {scrape_errors}" if scrape_errors else ""
        raise ValueError(f"No job postings with descriptions were found for '{term}'.{detail}")

    query_tokens = matcher.build_query_tokens(profile, text)
    results, corpus_size = matcher.rank_jobs(jobs, query_tokens, top_k=number_jobs)

    return {
        "text": text,
        "term": term,
        "auto_detected": not title_override.strip(),
        "profile": profile,
        "query_tokens": query_tokens,
        "results": results,
        "corpus_size": corpus_size,
        "scrape_errors": scrape_errors,
    }

# Showing the Results
def show_results(match):
    profile = match["profile"]
    source = "detected from your resume" if match["auto_detected"] else "entered by you"
    years = profile["years_experience"]

    st.markdown(f"**Job title searched:** {match['term']} *({source})*")
    st.markdown(
        f"**Years of experience:** {years if years is not None else 'not found'}  \n"
        f"**Degrees:** {', '.join(profile['degrees']) or 'none found'}  \n"
        f"**Certifications:** {', '.join(profile['certifications']) or 'none found'}  \n"
        f"**Skills found:** {len(profile['skills'])}"
    )
    st.caption(f"BM25 ranked {match['corpus_size']} scraped job descriptions against resume")

    for site, error in match['scrape_errors'].items():
        st.warning(f"{site}: {error}")

    if match["results"].empty:
        st.write("No scraped job descriptions found")
    else:
        st.dataframe(
            match["results"],
            hide_index=True,
            column_config={
                "score": st.column_config.NumberColumn("BM25 Score", format="%.2f"),
                "matched_terms": st.column_config.TextColumn("Matched terms", width="large"),
                "url": st.column_config.LinkColumn("Link", display_text="Open")
            }
        )

    with st.expander("Entities found in your resume & BM25 query"):
        st.write("**BM25 query tokens:**", " ".join(match["query_tokens"]))

# File Upload Section
def file_upload():
    # Step 1: Uploading File & Select Filters
    with st.container(horizontal_alignment="center"):
        c1, c2 = st.columns(2, gap="large")

        # Upload Resume Column
        c1.subheader("1. Upload Resume")
        data = c1.file_uploader("Upload Resume", type="pdf", accept_multiple_files=False)
        if data is not None:
            with c1.expander("Preview Resume", expanded=False):
                st.pdf(data)

        # Filters Column
        c2.subheader("2. Select Filters")
        job_sites = c2.pills(
            label="Pick Job Sites",
            options=["Indeed", "LinkedIn", "Zip Recruiter", "Glassdoor", "Google"],
            selection_mode="multi",
        )
        number_jobs = c2.slider(
            label="Number of Jobs to Return",
            min_value=5,
            max_value=10,
            value=5,
        )
        hours_old = c2.slider(
            label="Check Days",
            min_value=1,
            max_value=14,
            value=1
        )*24
        title_override = c2.text_input(
            "Job title (optional)",
            placeholder="Leave blank to detect it from your resume",
        )

        if c2.button("Find Top Jobs", type="primary"):
            if data is None:
                c2.warning("Please upload a resume (PDF).")
            elif not job_sites:
                c2.warning("Please select at least one job site.")
            else:
                try:
                    with c2:
                        with st.spinner("Reading your resume and scraping jobs (this can take a minute)..."):
                            st.session_state["match"] = run_match(
                                data, job_sites, number_jobs, hours_old, title_override
                            )
                except ValueError as err:
                    st.session_state.pop("match", None)
                    c2.error(str(err))
                except Exception as err:   # scraper / network problems
                    st.session_state.pop("match", None)
                    c2.error(f"Something went wrong while matching: {err}")
                    c2.exception(err)

    st.divider()

    # Top Jobs Container (results live in session_state so they survive Streamlit reruns)
    with st.container(horizontal_alignment="center"):
        st.subheader("3. Top Jobs")
        match = st.session_state.get("match")
        if match is not None:
            show_results(match)
        else:
            st.write("Upload a resume, pick at least one job site, then click **Find Top Jobs**.")