# Information Retrieval Project - introduction.py

"""
First page of the Streamlit app.
Introduces the project, group members, basic functionality of project.
"""

# Imports
import streamlit as st

# Project Overview Container
with st.container(horizontal_alignment="center"):
    c1, c2 = st.columns(2)

    c1.header("Project Overview")
    c1.markdown("""
        This project aims to improve job hunting capabilities by matching a user's resume to **frequent, real-world job listings**.
        By scraping job board content from sites like Indeed and LinkedIn, we can develop a corpus. This will be **relevant** to
        the user's required job title based on their resume content and additional filters (e.g. job sites and how many days to check
        prior).\n
        
        Users will receive a list of jobs **relevant** to their resume from most relevant to least relevant. Each would be accompanied
        by their listing link so users can **directly access** it without further navigation. It also contains the common skills between the resume
        and the job's description.
    """, width=500)

    c2.image("media/job-market.webp", width='content')

st.divider()

# Workflow Container
with st.container():
    st.header("Workflow")
    st.markdown("""
            1. User uploads their resume to the system
            2. Adjust any filters such as job sites to scrape and how recent the listings are (14 days max)
            3. Create corpus based on filters and job title from resume
            4. Create a new query based on the resume with most important features (e.g. skills, experience)
            5. Use the BM25 ranking algorithm to score the query with the corpus documents
            6. Return the relevant documents in order from highest to lowest relevance
        """)
    st.image("media/workflow.png")