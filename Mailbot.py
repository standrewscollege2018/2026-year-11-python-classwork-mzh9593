#This bot will spam an email address with emails
import os
import smtplib
from email.message import EmailMessage
EMAIL_ADDRESS = "mailbot6969420@gmail.com"
EMAIL_PASSWORD = "TESTING6969"
def send_plain_email(to_address: str, subject: str, body: str):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = to_address
    msg.set_content(body)

    with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
        smtp.starttls()
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)
        print(f"Email sent to {to_address}!")


send_plain_email("mzh9593@stacmail.net", "penis", "penis")
