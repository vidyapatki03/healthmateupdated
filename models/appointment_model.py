# models/appointment_model.py

from db import get_connection
from datetime import datetime

# -------------------- Book an appointment --------------------
def book_appointment(user_id, doctor_id, date, time, description, appointment_type, fee):
    conn = get_connection()
    cursor = conn.cursor()

    # Combine date and time into a single datetime object
    appointment_datetime = datetime.combine(date, time)

    cursor.execute("""
        INSERT INTO appointments (user_id, doctor_id, appointment_date, appointment_type, description, fee)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (user_id, doctor_id, appointment_datetime, appointment_type, description, fee))

    conn.commit()
    conn.close()

# -------------------- Get appointments for a doctor --------------------
def get_doctor_appointments(doctor_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT a.*, u.name AS patient_name
        FROM appointments a
        JOIN users u ON a.user_id = u.user_id
        WHERE a.doctor_id = %s
        ORDER BY a.appointment_date
    """, (doctor_id,))
    appointments = cursor.fetchall()
    conn.close()
    return appointments
####
def book_appointment(user_id, doctor_id, date, time, description, appointment_type, fee):
    conn = get_connection()
    cursor = conn.cursor()

    appointment_datetime = datetime.combine(date, time)

    cursor.execute("""
        INSERT INTO appointments (user_id, doctor_id, appointment_date, appointment_type, description, fee)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (user_id, doctor_id, appointment_datetime, appointment_type, description, fee))

    conn.commit()
    conn.close()
