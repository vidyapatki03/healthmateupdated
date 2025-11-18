from models.lab_model import get_user_lab_tests, mark_report_sent

def fetch_lab_tests(user_id):
    return get_user_lab_tests(user_id)

def update_report_status(test_id):
    mark_report_sent(test_id)

