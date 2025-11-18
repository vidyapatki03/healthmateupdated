import streamlit as st
from controllers.doctor_controller import doctor_login

def doctor_login_view():
    st.header(" Doctor Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = doctor_login(email, password)
        if user:
            st.success(f"Welcome Dr. {user['name']}!")
            # You can redirect to doctor dashboard here
            st.session_state["doctor"] = user
        else:
            st.error("Invalid credentials or account not found.")
