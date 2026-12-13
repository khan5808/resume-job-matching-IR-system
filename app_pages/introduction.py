# Information Retrieval Project - introduction.py

"""
First page of the Streamlit app.
Introduces the project, group members, basic functionality of project.
"""

# Imports
import pandas as pd
import altair as alt
import streamlit as st

# Constants
UNDEREMPLOYMENT_DATA = "app_pages/underemployment_rates.csv"

# Data caching for the only visualization
@st.cache_data(ttl=3600)
def load_data(path=UNDEREMPLOYMENT_DATA):
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"], format="%m/%d/%y")
    long_df = df.melt(id_vars="Date", var_name="Group", value_name="Rate")
    return long_df

# Project Overview Container
with st.container(horizontal_alignment="center"):
    st.header("Project Overview")
    st.markdown("""
            This project aims to improve job hunting capabilities by matching a user's resume to **frequent, real-world job listings**.
            By scraping job board content from sites like Indeed and LinkedIn, we can develop a corpus. This will be **relevant** to
            the user's required job title based on their resume content and additional filters (e.g. job sites and how many days to check
            prior).\n

            Users will receive a list of jobs **relevant** to their resume from most relevant to least relevant. Each would be accompanied
            by their listing link so users can **directly access** it without further navigation. It also contains the common skills between the resume
            and the job's description.
        """, width='content')

st.divider()

# Motivation Container
with st.container(horizontal_alignment="center"):
    c1, c2 = st.columns(2, gap='large')

    # Research behind project
    c1.header("Motivation")
    c1.markdown("""
        Recent graduates have encountered the **toughest** entry-level labor market in **five** years, contributing to both
        increased underemployment and unemployment rates. **Underemployment** is defined as a college grad working in a field
        unrelated to their skill set, earning less pay in their field, and/or working less hours compared to the standard worker.\n\n
        The visible increased in **skills-based hiring** has created a disconnect between graduates and educators when applying for entry-level positions.
        This stronger emphasis on internships, project-based learning, and employment during college enrollment made it more **difficult** to
        find stable employment.
    """)
    # Important metrics
    c1.metric("2025 Grads Degree-Related Employment", "30%", border=True, help="Forbes 2026")
    c1.metric("Recent College Grads Underemployed", "42%", border=True, help="Forbes 2026")
    c1.metric("Employers Including Skills in Job Description", "> 80%", border=True, help="NACE 2026")

    # Underemployment graph (Federal bank reserve NY)
    df = load_data()
    chart = alt.Chart(df).mark_line(
        point=alt.OverlayMarkDef(filled=True, size=5),
        strokeWidth=3
    ).encode(
        x=alt.X("Date:T", title="Date", axis=alt.Axis(format="%Y", tickCount="year")),
        y=alt.Y(
            "Rate:Q",
            title="Underemployment Rate (%)",
            scale=alt.Scale(domain=[20, 50])
        ),
        color=alt.Color("Group:N", legend=alt.Legend(orient="bottom-right")),
        tooltip=[
            alt.Tooltip("Date:T", format="%b %Y", title="Date"),
            alt.Tooltip("Group:N"),
            alt.Tooltip("Rate:Q", format=".1f", title="Rate (%)"),
        ]
    ).properties(height=600)
    c2.subheader("Underemployment Rates for Recent College Graduates", text_alignment="center")
    c2.altair_chart(chart, width='stretch')
    c2.caption("Data Acquired From Federal Reserve Bank of NY - Updated Nov. 2, 2026", text_alignment="center")

st.divider()

# Proposed Solution Container
with st.container():
    st.header("Proposed Solution")
    l, m, r = st.columns(3, gap="large")

    # Input Explanation
    l.subheader("INPUT", text_alignment="center")
    l.markdown("""
        A user will **upload** their resume to our system. This only takes **one** resume at a time, and it MUST be in
        PDF format. This project currently does not handle other file types. Additionally, the resume must **not** be an
        image scan of a resume. Downloading it directly from services such as Google Docs or MS Word as a PDF is best
        case scenario.
    """, text_alignment="center")

    # Extract Explanation
    m.subheader("EXTRACT", text_alignment="center")
    m.markdown("""
        Using text extraction technologies and NLP entity mapping, the **most important** features of the resume will be
        extracted. It will be formed into a **simple query** that best represents the resume. There are instances where some
        features such as *years of experience* may not be calculated accurately due to current limitations.
    """, text_alignment="center")

    # Output Explanation
    r.subheader("OUTPUT", text_alignment="center")
    r.markdown("""
        The resume, in combination with additional filters specified by the user, will be used to determine the top jobs
        that **best match** with the resume content. These jobs are scraped from job board sites (e.g. LinkedIn,
        Indeed), and can be as recent as the past **24 hours**. Note that some proxies prevent frequent scraping, so repeated
        use is **not recommended**.
    """, text_alignment="center")

st.divider()

# Diagram Container
with st.container():
    st.header("Project Diagram")
    l, r = st.columns(2)
    # Workflow Images
    l.image("media/workflow-1.png")
    r.image("media/workflow-2.png")
    st.caption("Project Diagram for Resume to Job Matching System", text_alignment="center")