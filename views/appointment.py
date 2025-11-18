# views/appointment.py
import streamlit as st
from controllers.appointment_controller import create_appointment
from models.user_model import get_all_doctors

def appointment_view():
    st.title(" Book an Appointment")

    # Check login status
    if not st.session_state.get("logged_in"):
        st.warning("Please log in to book an appointment.")
        return

    user_id = st.session_state["user_id"]
    doctors = get_all_doctors()

    if not doctors:
        st.error("No doctors available at the moment.")
        return

    # Build display labels with full doctor info
    doctor_labels = [
        f"{doc['name']} — {doc.get('specialization', 'General')} ({doc.get('degree', 'MBBS')}) 📞 {doc.get('phone_number', 'N/A')}"
        for doc in doctors
    ]

    selected_label = st.selectbox("Choose a doctor", options=doctor_labels)

    if selected_label:
        selected_index = doctor_labels.index(selected_label)
        selected_doc = doctors[selected_index]

        # Appointment details
        date = st.date_input("Select appointment date")
        time = st.time_input("Select appointment time")
        appointment_type = st.radio("Appointment Type", ["Virtual Checkup", "Report Review"])
        description = st.text_area("Describe your issue")

        # Fee logic
        fee_virtual = selected_doc.get("fee_virtual", 500)
        fee_report = selected_doc.get("fee_report", 300)
        fee = fee_virtual if appointment_type == "Virtual Checkup" else fee_report

        st.write(f" Fee: ₹{fee}")

        # Booking button
        if st.button("Book Appointment"):
            create_appointment(
                user_id=user_id,  #  FIXED: was patient_id
                doctor_id=selected_doc["user_id"],
                date=date,
                time=time,
                description=description,
                appointment_type=appointment_type,
                fee=fee
            )
            st.success(" Appointment booked successfully!")

            # 🔔 Optional: Notify doctor (placeholder)
            st.info(f"Doctor {selected_doc['name']} has been notified of your appointment.")

