# Imports
import streamlit as st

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
    # Step 1: Uploading File & Preview
    st.subheader("1. Upload Resume")
    data = st.file_uploader("Upload file", type="pdf")

    if data is not None:
        with st.expander("Resume Preview", expanded=False):
            st.pdf(data)