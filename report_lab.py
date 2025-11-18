from utils.email_service import send_email_with_attachment

send_email_with_attachment(
    to_email="patient@example.com",
    subject="Your Lab Report",
    body="Dear patient, please find your lab report attached.",
    file_path="reports/lab_report_123.pdf"
)
