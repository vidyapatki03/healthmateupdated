"""
Dashboard controller: handles metrics and summaries for user and doctor dashboards.
"""

from models.appointment_model import get_user_appointments
from models.lab_model import get_user_lab_tests
from models.medicine_model import get_user_medicine_orders

def get_user_metrics(user_id):
    appointments = get_user_appointments(user_id)
    lab_tests = get_user_lab_tests(user_id)
    medicines = get_user_medicine_orders(user_id)

    return {
        "appointments": len(appointments),
        "lab_tests": len(lab_tests),
        "medicines": len(medicines)
    }
