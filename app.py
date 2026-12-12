# Information Retrieval Project - app.py

# Imports
import streamlit as st

# Configurations for the entire app
def page_configurations():
    st.set_page_config(
        page_title="Information Retrieval Project",
        page_icon="📄",
        layout="wide"
    )

    st.title("Information Retrieval Project: Resume to Job Matching System", text_alignment='center')
    st.divider()

    with st.bottom:
        st.caption("© Resume-Job Matching System | Zeeshan Khan, Sameer Ramkissoon | CSCI-626 Information Retrieval | Professor Houwei Cao")

# Running App
if __name__ == "__main__":
    page_configurations()
    page = st.navigation(
        [
            st.Page("app_pages/introduction.py", title="Introduction"),
            st.Page("app_pages/ir_system.py", title="Job Matcher"),
            st.Page("app_pages/references.py", title="References"),
        ]
    )

    page.run()

