import streamlit as st
from components.sidebar import render_sidebar
from components.dashboard import render_dashboard
from agents.newsletter import render_newsletter_agent
from agents.youtube import render_youtube_agent
from agents.course import render_course_agent

st.set_page_config(page_title="Homebase", layout="wide")

if "active_page" not in st.session_state:
    st.session_state["active_page"] = "Dashboard"

render_sidebar()

page = st.session_state["active_page"]
if page == "Dashboard":
    render_dashboard()
elif page == "Newsletter Agent":
    render_newsletter_agent()
elif page == "YouTube Agent":
    render_youtube_agent()
elif page == "Course Agent":
    render_course_agent()
