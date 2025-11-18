import streamlit as st
from models.user_model import update_user_password

def reset_password_view():
    st.title(" Reset Your Password")

    if not st.session_state.get("logged_in"):
        st.warning("Please log in to reset your password.")
        return

    user_id = st.session_state["user_id"]

    new_password = st.text_input("New Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")

    if st.button("Reset Password"):
        if new_password != confirm_password:
            st.error(" Passwords do not match.")
        elif len(new_password) < 6:
            st.error(" Password must be at least 6 characters.")
        else:
            success = update_user_password(user_id, new_password)
            if success:
                st.success(" Password updated successfully.")
            else:
                st.error(" Failed to update password.")
