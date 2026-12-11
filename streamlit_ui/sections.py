# Information Retrieval Project - sections.py

# Imports
import streamlit as st
from bm25_utils import extract_pdf, load_jobs, tokenize_text

# Page Configurations
def page_configurations():
    st.set_page_config(
        page_title="Information Retrieval Project",
        page_icon="📄",
        layout="wide"
    )

    with st.sidebar:
        st.write("Sidebar Content")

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

# File Upload Section
def file_upload():
    extracted_text = None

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
            options=["Indeed", "LinkedIn"],
            selection_mode="multi",
        )
        number_jobs = c2.slider(
            label="Number of Jobs to Return",
            min_value=5,
            max_value=10,
        )
        if c2.button("Find Top Jobs", type="primary"):
            if len(job_sites) > 0 and number_jobs > 0 and data is not None:
                c2.write("Finding top jobs...")
                extracted_text = extract_pdf.read_pdf(data)
            else:
                c2.write("Please select at least one job site")

    st.divider()

    # Top Jobs Container
    with st.container(horizontal_alignment="center"):
        st.subheader("3. Top Jobs")
        if extracted_text is not None:
            # st.write(extracted_text)
            jobs = load_jobs.retrieve_jobs(job_sites, results=number_jobs)
            jobs['tokens'] = tokenize_text.tokenize_filter(jobs['description'])
            st.dataframe(jobs['tokens'])

            # st.write(tokenize_text.tokenize_filter(extracted_text))
        else:
            st.write("Please select at least one job site")