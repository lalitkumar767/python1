import smtplib
import ssl
from email.message import EmailMessage
from getpass import getpass

sender = "lalitttkumar07@gmail.com"
receiver = "itsashokumar1011@gmail.com"
password = getpass("Enter your Gmail app password: ")

message = EmailMessage()
message["Subject"] = "Test Email"
message["From"] = sender
message["To"] = receiver
message.set_content("Hello,\nThis email was sent using Python SMTP.By the lalit kumar (Python Developer). ")

try:
    context = ssl.create_default_context()
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.starttls(context=context)
        server.login(sender, password)
        server.send_message(message)
    print("Email sent successfully!")

except smtplib.SMTPAuthenticationError:
    print("Login failed: email ID or app password is wrong.")
except (smtplib.SMTPException, OSError) as e:
    print(f"Email not sent: {e}")

#konklzsiqyqmbhkz  