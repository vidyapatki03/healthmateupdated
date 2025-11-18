import streamlit as st

# -------------------- Import Views --------------------
from views.login import login_view
from views.signup import signup_view
from views.reset_password import reset_password_view
from views.user_dashboard import user_dashboard_view
from views.doctor_dashboard import doctor_dashboard_view
from views.appointment import appointment_view
from views.virtual_checkup import virtual_checkup_view
from views.report import report_view
from views.lab_test import lab_test_view
from views.chatbot import chatbot_view
from views.medicine import medicine_view  

# -------------------- Page Config --------------------
st.set_page_config(page_title="HealthMate", layout="wide")

# -------------------- Sidebar Navigation --------------------
st.sidebar.title(" HealthMate")
page = st.sidebar.selectbox("Choose a page", [
    "Login",
    "Reset Password",
    "User Dashboard",
    "Doctor Dashboard",
    "Book Appointment",
    "Virtual Checkup",
    "Report",
    "Lab Test",
    "Medicine",         
    "Home Remedies"      
])

# -------------------- Route to Selected View --------------------
if page == "Login":
    login_view()
elif page == "Reset Password":
    reset_password_view()
elif page == "User Dashboard":
    user_dashboard_view()
elif page == "Doctor Dashboard":
    doctor_dashboard_view()
elif page == "Book Appointment":
    appointment_view()
elif page == "Virtual Checkup":
    virtual_checkup_view()
elif page == "Report":
    report_view()
elif page == "Lab Test":
    lab_test_view()
elif page == "Medicine":   
    medicine_view()
elif page == "Home Remedies":
    chatbot_view()

