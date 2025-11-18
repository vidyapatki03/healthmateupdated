from db import get_connection

def get_user_lab_tests(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT test_id, test_name, status, report_email_sent
        FROM lab_tests
        WHERE user_id = %s
        ORDER BY test_id DESC
    """, (user_id,))
    tests = cursor.fetchall()
    conn.close()
    return tests

def mark_report_sent(test_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE lab_tests SET report_email_sent = TRUE WHERE test_id = %s
    """, (test_id,))
    conn.commit()
    conn.close()
