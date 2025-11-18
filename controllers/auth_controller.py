#auth_controller.py
from models.user_model import (
    authenticate_user,
    register_user,
    update_user_password,
    get_user_by_id,
    get_user_by_email,
    get_user_lab_tests
)
from db import get_connection

# -------------------- Login Controller --------------------
def login_controller(email, password):
    return authenticate_user(email, password)

# -------------------- Signup Controller --------------------
def signup_controller(name, email, password, role):
    return register_user(name, email, password, role)

# -------------------- Reset Password Controller --------------------
def reset_password_controller(user_id, new_password):
    return update_user_password(user_id, new_password)

# -------------------- Get All Doctors --------------------
def get_all_doctors():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT user_id, name, email FROM users WHERE role = 'doctor'")
    rows = cursor.fetchall()
    conn.close()

    doctors = []
    for row in rows:
        doctors.append({
            "user_id": row["user_id"],
            "name": row["name"],
            "email": row["email"]
        })
    return doctors

# -------------------- Get Lab Tests for a User --------------------
def get_user_lab_tests_controller(user_id):
    return get_user_lab_tests(user_id)

# -------------------- Mark Lab Report as Sent --------------------
def mark_report_sent(test_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE lab_tests SET report_email_sent = TRUE WHERE test_id = %s
    """, (test_id,))
    conn.commit()
    conn.close()
