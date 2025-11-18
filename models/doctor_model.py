from db import get_connection

def get_doctor_appointments(doctor_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT a.appointment_id, a.date, a.time, u.name AS patient_name, a.status
        FROM appointments a
        JOIN users u ON a.user_id = u.user_id
        WHERE a.doctor_id = %s
        ORDER BY a.date, a.time
    """, (doctor_id,))
    appointments = cursor.fetchall()
    conn.close()
    return appointments

def get_doctor_lab_reports(doctor_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT l.test_id, l.test_name, l.status, u.name AS patient_name
        FROM lab_tests l
        JOIN users u ON l.user_id = u.user_id
        WHERE l.doctor_id = %s
        ORDER BY l.test_id DESC
    """, (doctor_id,))
    reports = cursor.fetchall()
    conn.close()
    return reports
