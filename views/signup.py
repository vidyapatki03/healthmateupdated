import streamlit as st
from controllers.auth_controller import signup_controller

def signup_view():
    st.title(" Sign Up")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["user", "doctor"])

    if st.button("Create Account"):
        success = signup_controller(name, email, password, role)
        if success:
            st.success(" Account created successfully! You can now log in.")
        else:
            st.error(" Email already registered. Try logging in instead.")
