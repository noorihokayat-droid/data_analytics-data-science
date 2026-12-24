import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

# Sender and Receiver Email
sender_email = "noorihokayat@gmail.com"
receiver_email = "nhokayat@gmail.com"

# Gmail App Password
apppassword = "YOUR_APP_PASSWORD"

# Create Email Object
msg = MIMEMultipart()
msg["From"] = sender_email
msg["To"] = receiver_email
msg["Subject"] = "Customer Details"

# Customer Input
print("Enter Customer Details")
print("-" * 40)

name = input("Enter Name: ")
email = input("Enter Email: ")
mobile = input("Enter Mobile Number: ")
customer_message = input("Enter Message: ")

# Email Body
body = f"""
Hello,

Customer Details:

Name : {name}
Email : {email}
Mobile : {mobile}

Message :
{customer_message}
"""

# Attach Text Body
msg.attach(MIMEText(body, "plain"))

# Attachment Path
file_path = r"C:\Users\Noori Hokayat\OneDrive\Pictures\Screenshots\Screenshot.png"

server = None

try:

    # Check File Exists
    if os.path.exists(file_path):

        with open(file_path, "rb") as attachment:

            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())

            encoders.encode_base64(part)

            filename = os.path.basename(file_path)

            part.add_header(
                "Content-Disposition",
                f"attachment; filename={filename}"
            )

            msg.attach(part)

    else:
        print("Attachment file not found!")
        print(file_path)

    # Gmail SMTP Server
    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.starttls()

    server.login(sender_email, apppassword)

    server.sendmail(
        sender_email,
        receiver_email,
        msg.as_string()
    )

    print("Email Sent Successfully!")

except Exception as e:

    print("Error Sending Email")
    print("Reason:", e)

finally:

    if server is not None:
        server.quit()