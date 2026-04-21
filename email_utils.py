# email_utils.py

import smtplib
from email.mime.text import MIMEText

def send_email(to_email, result):
    sender_email = "anushkasuryavanshi717@gmail.com"
    password = "papa@1928"

    message = MIMEText(f"Your predicted result is: {result}")
    message['Subject'] = "Student Performance Result"
    message['From'] = sender_email
    message['To'] = to_email

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login("anushkasuryavanshi717@gmail.com", "ilru nlvt wadq hach")
    server.send_message(message)
    server.quit()