# send email via smtp
from http import server
import smtplib
from email.mime.text import MIMEText # mime - multipurpose internet mail extensions
from email.mime.multipart import MIMEMultipart # multipart - allows sending multiple parts in one email (e.g., text and attachments)
from email.mime.base import MIMEBase # base - base class for all MIME messages
from email import encoders # encoders - used to encode attachments  means hide the content

# set a email for receiver OR sender information
sender_email = "noorihokayat@gmail.com"
receiver_email = "nhokayat@gmail.com"

#set app password for sender email
apppassword = "hytdpeuiiyngxzfu" # replace with your actual app password

#create  a email services to send email
message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = "For sending email of customers details"

#send email text message
print("Please enter your details to send email:")
print("--------------------------------------------------")
name = input("Enter your name: ")
email = input("Enter your email: ")
mobile = input("Enter your mobile number: ")
customer_message=input("Enter your message: ")
body = "hello \n customer name is " + name + "\ncustomer email is " + email + "\ncustomer mobile number is " + mobile + "\n\n" + customer_message
print(message.as_string())
message.attach(MIMEText(body, "plain"))

file_path = r"C:\Users\Noori Hokayat\OneDrive\Pictures\Screenshots\Screenshot 2026-09-12 111641.png" 
#use an exception handling to send email
try:
    #connect email via gmail server
    with open(file_path, 'rb') as attachment:
        part = MIMEBase("application", "octet-stream") #octet-stream - binary data, used for attachments
        part.set_payload(attachment.read())
        encoders.encode_base64(part)

        #attachment formate read  in web browser
        part.add_header(
            "Content-Disposition",
            f"attachment; filename= {file_path}",
        )
        message.attach(part)

    server = smtplib.SMTP("smtp.gmail.com", 587) # smtp - simple mail transfer protocol, 587 - port number for secure email sending
    server.starttls() # starttls - starts TLS encryption for secure email sending
    server.login(sender_email, apppassword) # login - authenticate sender email with app password
    #send email here
    server.sendmail(sender_email, receiver_email, message.as_string()) # sendmail - sends email from sender to receiver 
    #print success message if email sent successfully
    print("Email sent successfully!")


except Exception as e:
    print("Error: unable to send email. Please check your internet connection and try again.")
    print("Error details:", str(e))

finally:
    server.quit()
