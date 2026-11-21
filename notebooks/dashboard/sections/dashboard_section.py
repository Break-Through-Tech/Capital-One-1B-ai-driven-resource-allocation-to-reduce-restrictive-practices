
import streamlit as st

title_col, c1 = st.columns([6, 1])

title_col.title("Restraint & Seclusion Dashboard")

if c1.button("How to use this dashboard"):
    st.switch_page("sections/faq.py")
