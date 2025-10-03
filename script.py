import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Email configuration
smtp_host = "smtp.gmail.com"
smtp_port = 465
smtp_username = ""  # Your Gmail address
smtp_password = ""  # Your Gmail app password

# Email details
sender_email = smtp_username
receiver_email = ""  # Replace with the recipient's email
subject = "Test Email from Python"
body = """\
Good morning 

this is a testing mail using python 
"""

try:
    # Create MIMEText object for the email
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    # Connect to the Gmail SMTP server
    with smtplib.SMTP_SSL(smtp_host, smtp_port) as server:
        server.login(smtp_username, smtp_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())

    print("Email sent successfully!")
except Exception as e:
    print(f"An error occurred: {e}")
