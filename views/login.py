# login.py
import streamlit as st
from controllers.auth_controller import login_controller, signup_controller
import re

def login_view():
    st.title(" Login to HealthMate")

    tab1, tab2 = st.tabs(["Login", "Register"])

    # -------------------- LOGIN --------------------
    with tab1:
        st.subheader("Login")
        role = st.radio("Login as", ["User", "Doctor"], horizontal=True)
        email = st.text_input("Email").strip().lower()
        password = st.text_input("Password", type="password")

        if st.button("Login", key="login_btn"):
            if not email or not password:
                st.error("Please enter both email and password.")
            else:
                user = login_controller(email, password)
                if user:
                    if user["role"].lower() != role.lower():
                        st.error(f"This account is not registered as a {role}.")
                    else:
                        st.session_state["logged_in"] = True
                        st.session_state["user_id"] = user["user_id"]
                        st.session_state["role"] = user["role"]
                        st.session_state["email"] = user["email"]
                        st.success(f"Welcome {user['name']}!")
                else:
                    st.error("Invalid credentials or account not found.")

    # -------------------- REGISTER --------------------
    with tab2:
        st.subheader("Register")
        name = st.text_input("Full Name")
        reg_email = st.text_input("Email", key="reg_email").strip().lower()
        reg_password = st.text_input("Password", type="password", key="reg_pass")
        reg_role = st.selectbox("Registering as", ["user", "doctor"])

        if st.button("Register", key="register_btn"):
            if not name or not reg_email or not reg_password:
                st.error("All fields are required.")
            elif not re.match(r"[^@]+@[^@]+\.[^@]+", reg_email):
                st.error("Invalid email format.")
            elif len(reg_password) < 6:
                st.error("Password must be at least 6 characters.")
            else:
                success = signup_controller(name, reg_email, reg_password, reg_role)
                if success:
                    st.success("Registered successfully! Please log in.")
                else:
                    st.error("Email already registered or registration failed.")
