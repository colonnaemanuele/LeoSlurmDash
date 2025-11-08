import streamlit as st

pages = [
    st.Page("pages/dashboard.py", title="Dashboard"),
    st.Page("pages/billing.py", title="Billing"),
]

pg = st.navigation(pages, position="sidebar")
pg.run()

