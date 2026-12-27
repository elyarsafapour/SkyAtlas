from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="SkyAtlas",
    page_icon="🌍",
    layout="wide"
)

html_file = Path(__file__).parent / "dist" / "index.html"

st.iframe(html_file, height=940)


