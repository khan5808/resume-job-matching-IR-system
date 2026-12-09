# Imports
import streamlit as st
from streamlit_ui import sections

# Page Configuration Function
def page_configurations():
    st.set_page_config(page_title="Information Retrieval Project", page_icon="📄", layout="wide")

    st.title("Information Retrieval Project: Resume to Job Matching System")

    st.divider()

# Loading the Streamlit UI
if __name__ == '__main__':
    page_configurations()
