import streamlit as st
from controllers.lab_controller import fetch_lab_tests, update_report_status
from utils.email_service import send_email_with_attachment

def lab_test_view():
    st.title(" Your Lab Test Dashboard")

    if not st.session_state.get("logged_in"):
        st.warning("Please log in to view your lab test results.")
        return

    user_id = st.session_state.get("user_id")
    if not user_id:
        st.error(" User session not found. Please log in again.")
        return

    # -------------------- Book New Lab Test --------------------
    st.markdown("###  Book a New Lab Test")
    available_tests = [
        "Complete Blood Count",
        "Liver Function Test",
        "Thyroid Profile",
        "Blood Sugar",
        "Vitamin C",
        "Vitamin D",
        "Lipid Profile",
        "Kidney Function Test"
    ]
    selected_test = st.selectbox("Select a test", available_tests)
    preferred_date = st.date_input("Preferred test date")
    if st.button(" Book Lab Appointment"):
        st.success(f" Your appointment for **{selected_test}** on **{preferred_date}** has been booked. A lab technician will contact you soon.")

    # -------------------- Existing Lab Test Results --------------------
    st.markdown("---")
    st.markdown("###  Your Test History")

    tests = fetch_lab_tests(user_id)

    if not tests:
        st.info(" No lab test records found for your account.")
        return

    for test in tests:
        with st.container():
            st.markdown(f"####  {test['test_name']}")
            st.markdown(f"**Status:** `{test['status']}`")
            st.markdown(f"**Report Sent:** {' Yes' if test['report_email_sent'] else '❌ No'}")

            if test['status'].lower() == "pending":
                if st.button(" Request Sample Collection", key=f"sample_{test['test_id']}"):
                    st.success(" A lab technician will contact you shortly to collect your sample.")

            if test['status'].lower() == "completed" and not test['report_email_sent']:
                if st.button("Email My Report", key=f"send_{test['test_id']}"):
                    report_path = f"reports/lab_report_{test['test_id']}.pdf"
                    user_email = st.session_state.get("email", "user@example.com")

                    sent = send_email_with_attachment(
                        to_email=user_email,
                        subject=f"Lab Report: {test['test_name']}",
                        body="Dear patient,\n\nPlease find your lab report attached.\n\nRegards,\nHealthMate Lab Team",
                        file_path=report_path
                    )

                    if sent:
                        update_report_status(test['test_id'])
                        st.success(" Your report has been emailed successfully.")
                    else:
                        st.error(" Failed to send the report. Please try again later.")
