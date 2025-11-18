import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email_with_attachment(to_email, subject, body, file_path=None, generate_pdf_from_text=None):
    try:
        sender_email = "your_email@example.com"
        sender_password = "your_app_password"  # Use app password if using Gmail

        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = to_email
        msg["Subject"] = subject

        msg.attach(MIMEText(body, "plain"))

        # Optional: attach PDF if provided
        if file_path:
            with open(file_path, "rb") as f:
                from email.mime.application import MIMEApplication
                part = MIMEApplication(f.read(), Name="report.pdf")
                part['Content-Disposition'] = 'attachment; filename="report.pdf"'
                msg.attach(part)

        # Optional: generate PDF from text
        if generate_pdf_from_text:
            from fpdf import FPDF
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            for line in generate_pdf_from_text.split("\n"):
                pdf.cell(200, 10, txt=line, ln=True)
            pdf.output("generated.pdf")

            with open("generated.pdf", "rb") as f:
                from email.mime.application import MIMEApplication
                part = MIMEApplication(f.read(), Name="generated.pdf")
                part['Content-Disposition'] = 'attachment; filename="generated.pdf"'
                msg.attach(part)

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, to_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print("Email error:", e)
        return False
