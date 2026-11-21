
import streamlit as st

st.set_page_config(page_title="Restraint & Seclusion Dashboard", layout="wide")

dashboard_section = st.Page("sections/dashboard_section.py", title = "Dashboard", icon="")

problem_statement = st.Page("sections/problem_statement.py", title = "Problem Statement", icon="")

data = st.Page("sections/data.py", title = "Data", icon="")

model = st.Page("sections/model.py", title = "Model", icon="")

faq = st.Page("sections/faq.py", title = "How to use this dashboard", icon="")

team = st.Page("sections/team.py", title = "Our team", icon="")

navigation = st.navigation({ "": [dashboard_section], "About" : [problem_statement, data, model, faq, team]})

navigation.run()
