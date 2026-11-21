
import pandas as pd
import streamlit as st

st.title("Data")

source_tab, ours_tab = st.tabs([":material/database: Our source: CRDC",
                                ":material/bar_chart: Our data"])


with source_tab:
    st.subheader("Civil Rights Data Collection (CRDC)")
    st.markdown(
        "Our own Description"
    )

    c1, c2= st.columns(2)
    with c1, st.container(border=True):
        st.caption("Years used")
        st.markdown("**2017-2024**")
    with c2, st.container(border=True):
        st.caption("Tables used")
        st.markdown("**Restraint, seclusion, enrollment, school support, ...**")

    b1, b2, _ = st.columns([1, 1, 3])
    b1.link_button("CRDC website", "https://www.ed.gov/laws-and-policy/civil-rights-laws/civil-rights-data-collection-crdc/civil-rights-data",
                   icon=":material/open_in_new:")
    b2.link_button("CRDC Data Files",
                   "https://civilrightsdata.ed.gov/data",
                   icon=":material/open_in_new:")

    with st.expander("Limitations and how we cleaned the data"):
        st.markdown("""
- Step 1 ...
- Step 2 ... 
""")


# Our section could show demographics etc. in the data, school types as well
