import streamlit as st
from controllers.doctor_controller import fetch_doctor_appointments, fetch_doctor_lab_reports

def doctor_dashboard_view():
    st.title("Doctor Dashboard")

    if not st.session_state.get("logged_in") or st.session_state.get("role") != "doctor":
        st.warning(" Access restricted to doctors only.")
        return

    doctor_id = st.session_state.get("user_id")
    st.markdown(f"Welcome, Doctor ID: `{doctor_id}`")

    # -------------------- Appointments --------------------
    st.subheader(" Upcoming Appointments")
    appointments = fetch_doctor_appointments(doctor_id)

    if not appointments:
        st.info("No upcoming appointments.")
    else:
        for appt in appointments:
            with st.expander(f"{appt['date']} at {appt['time']} with {appt['patient_name']}"):
                st.write(f"Status: `{appt['status']}`")
                st.button("Mark as Completed", key=f"complete_{appt['appointment_id']}")

    # -------------------- Lab Reports --------------------
    st.subheader(" Patient Lab Reports")
    reports = fetch_doctor_lab_reports(doctor_id)

    if not reports:
        st.info("No lab reports assigned.")
    else:
        for report in reports:
            with st.container():
                st.markdown(f"**{report['test_name']}** for **{report['patient_name']}**")
                st.write(f"Status: `{report['status']}`")
                if report['status'].lower() == "completed":
                    st.button("View Report", key=f"view_{report['test_id']}")
