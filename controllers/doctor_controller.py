from models.doctor_model import get_doctor_appointments, get_doctor_lab_reports

def fetch_doctor_appointments(doctor_id):
    return get_doctor_appointments(doctor_id)

def fetch_doctor_lab_reports(doctor_id):
    return get_doctor_lab_reports(doctor_id)
