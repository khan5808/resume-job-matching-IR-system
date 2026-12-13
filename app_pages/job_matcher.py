# Information Retrieval Project - job_matcher.py

"""
Second page of the Streamlit app.
Holds the actual system workflow for the project.
1. User input resume
2. User adjust filters to their desire
3. Showcase output DF of best matched jobs (ignore negative scores)
"""

# Imports
import streamlit as st
from helpers import section_helpers

# Showing Results Function
def show_results(match):
    # Gets the profile after inputting resume
    profile = match["profile"]

    # Source depicts what job title you want based on the resume header OR what you entered manually
    source = "detected from your resume" if match["auto_detected"] else "entered by you"

    # years experience can be not found even with resume content
    years = profile["years_experience"]

    st.markdown(f"**Job Wanted:** {match['term']} *({source})*")
    st.markdown(
        f"**Years Experience:** {years if years is not None else 'not found'}  \n"
        f"**Degrees:** {', '.join(profile['degrees']) or 'none found'}  \n"
        f"**Certifications:** {', '.join(profile['certifications']) or 'none found'}  \n"
        f"**Skills Found:** {len(profile['skills'])}  \n\n"
        f"**All Skills:** {', '.join(profile['skills']) or 'none found'}  \n"
    )

    st.caption(f"{match['corpus_size']} scraped job descriptions to compare with your resume")

    # Output any warnings with the sites scraped from
    # (e.g. zip_recruiter: response status code 307)
    for site, error in match['scrape_errors'].items():
        st.warning(f"{site}: {error}")

    # Output dataframe of the top ranked jobs that fit your resume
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
            },
        )

    # with st.expander("Entities found in your resume & BM25 query"):
    # st.write("**BM25 query tokens:**", " ".join(match["query_tokens"]))

# Workflow Description Container
with st.container():
    st.header("Workflow")
    l, r = st.columns(2, gap="large")
    l.markdown("""
            1. User uploads their resume to the system **(PDF format only)**
            2. Change any filters (e.g. job sites to scrape from, number of jobs to return)
            3. Resume content is **extracted** → job title and important features from NER process
            4. Develop the **corpus** of job listings using *Python-JobSpy* based on the job title and adjusted filters
            5. Create a **new query** based on the important features extracted (more efficient than full content)
            6. Perform same tokenization process for query and corpus
            7. Use the **BM25 ranking algorithm** on the query and corpus
            8. Output the top matched jobs related to the resume and the important features extracted
        """)

st.divider()

# Steps 1 & 2 Container: Uploading Resume & Changing Filters
with st.container(horizontal_alignment="center"):
    c1, c2 = st.columns(2, gap="large")

    # Upload Resume Column
    c1.header("1. Upload Resume")
    data = c1.file_uploader("Upload Resume", type="pdf", accept_multiple_files=False)
    if data is not None:
        with c1.expander("Preview Resume", expanded=False):
            st.pdf(data)

    # Filters Column
    c2.header("2. Select Filters")
    job_sites = c2.pills(
        label="Pick Job Sites",
        options=["Indeed", "LinkedIn", "Zip_Recruiter", "Glassdoor", "Google"],
        selection_mode="multi",
    )
    number_jobs = c2.slider(
        label="Number of Jobs to Return",
        min_value=5,
        max_value=10,
        value=5,
    )
    hours_old = c2.slider(
        label="Posted Within the Last (Days)",
        min_value=1,
        max_value=14,
        value=7,
        step=1,
    ) * 24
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
                        st.session_state["match"] = section_helpers.run_match(
                            data, job_sites, number_jobs, hours_old, title_override
                        )
            except ValueError as err:
                st.session_state.pop("match", None)
                c2.error(str(err))
            except Exception as err:  # scraper / network problems
                st.session_state.pop("match", None)
                c2.error(f"Something went wrong while matching: {err}")
                c2.exception(err)

st.divider()

# Top Jobs Container (results live in session_state so they survive Streamlit reruns)
with st.container(horizontal_alignment="center"):
    st.header("3. View Matched Jobs")
    match = st.session_state.get("match")
    if match is not None:
        show_results(match)
    else:
        st.write("Upload a resume, adjust your filters, then click **Find Top Jobs**.")