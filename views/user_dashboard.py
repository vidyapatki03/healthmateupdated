# user_dashboard
import streamlit as st
from models.user_model import get_user_by_id

def user_dashboard_view():
    st.title("User Dashboard")

    # Check login and role
    if not st.session_state.get("logged_in") or st.session_state.get("role") != "user":
        st.warning("Access denied. Please log in as a user.")
        return

    user_id = st.session_state.get("user_id")
    user = get_user_by_id(user_id)

    if not user:
        st.error("User data not found.")
        return

    # Display user profile
    st.subheader(" Profile Information")
    st.markdown(f"**Name:** {user['name']}")
    st.markdown(f"**Email:** {user['email']}")
    st.markdown(f"**Role:** {user['role'].capitalize()}")
