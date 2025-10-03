import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Email details
smtp_server = "mail.mailprovider.com"
smtp_port = 465
username = ""
password = ""
recipient_email = ""
base_subject = "Dynamic Subject "  # Base subject
num_emails = 2  # Number of emails to send

for i in range(1, num_emails + 1):
    subject = base_subject + str(i)  # Concatenate base subject with the current number
    body = "The test doesn't work on Iresponse"  # Body of the email
    message = MIMEMultipart()
    message["From"] = username
    message["To"] = recipient_email
    message["Subject"] = subject
    # Add body to email
    message.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
            server.login(username, password)
            text = message.as_string()
            server.sendmail(username, recipient_email, text)
            print(f"Email with subject '{subject}' sent successfully!", end='\r')
    except Exception as e:
        print(f"Failed to send email with subject '{subject}'. Error: {e}")
