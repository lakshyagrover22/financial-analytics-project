"""Beat the Bank · PSU Bank Analytics Dashboard (NMIMS Bengaluru group project)

Streamlit shows the dashboard from index.html, which sits in the same folder.
Run locally:  streamlit run app.py
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Beat the Bank · PSU Bank Analytics", page_icon="📊", layout="wide")

# remove Streamlit's own padding and header so the dashboard fills the page
st.markdown(
    "<style>.block-container{padding:0 !important;max-width:100% !important}"
    "header[data-testid='stHeader']{display:none}</style>",
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=1400, scrolling=True)
