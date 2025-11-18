# controllers/appointment_controller.py

from models.appointment_model import book_appointment, get_doctor_appointments

# Create a new appointment
def create_appointment(user_id, doctor_id, date, time, description, appointment_type, fee):
    book_appointment(user_id, doctor_id, date, time, description, appointment_type, fee)

# Fetch all appointments for a specific doctor
def fetch_doctor_appointments(doctor_id):
    return get_doctor_appointments(doctor_id)

