import streamlit as st

st.set_page_config(
    page_title="Gas & Hybrid Mileage",
    layout="wide",
)

pages = [
    st.Page("pages/home.py", title="Project overview", default=True),
    st.Page("pages/run_instructions.py", title="Run instructions"),
    st.Page("pages/interactive.py", title="Interactive mileage predictor"),
]

st.navigation(pages, position="top").run()
