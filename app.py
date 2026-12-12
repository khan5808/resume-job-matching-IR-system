# Information Retrieval Project - app.py

# Imports
import streamlit as st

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

page_configurations()
page = st.navigation(
    [
        st.Page("app_pages/introduction.py", title="Introduction"),
        st.Page("app_pages/ir_system.py", title="Job Matcher")
    ]
)

page.run()

