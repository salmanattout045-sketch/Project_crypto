import os
#import smtplib

#email=input("sender email :")
#reciving_email=input("receiving  email :")

#subject=input("subject :")
#message=input("message :")

#text=f"Subject: {subject}\n\n{message}"

#server = smtplib.SMTP("smtp.gmail.com",587)#Think of this as “connect to Gmail’s email server”.
#server.starttls()#starttls() → tells Gmail: “Hey, I want this connection to be secure.” Always do this before logging in.

#server.login(email,"khcq vjsz ipst ujok")
#server.sendmail(email,reciving_email,text)# sendmail() = “deliver this letter from A to B.”
#print(f"email has been sent to {reciving_email}")


#import smtplib
import os

#Email_Address = "salmanattout045@gmail.com"

#to_email = "martaurbanska@gmail.com"  # can be anything for debug server

#with smtplib.SMTP("localhost", 1025) as server:    #thats how we can send fake emails just for texting to the terminal using local host
    #subject = "grab dinner this weekend"
    #body = "How about saturday this weekend at 6pm?"

    #msg = f"Subject: {subject}\n\n{body}"

    #server.sendmail(Email_Address, to_email, msg)

#print("Email printed in debug server terminal")

#3.







import os
import smtplib

#email=input("sender email :")
#reciving_email=input("receiving  email :")

#subject=input("subject :")
#message=input("message :")

#text=f"Subject: {subject}\n\n{message}"

#server = smtplib.SMTP_SSL("smtp.gmail.com",465)# with this its better to use than regular SMTP cause we dont have to write stattls and ehlo so its a bit like shortcut


#server.login(email,"khcq vjsz ipst ujok")
#server.sendmail(email,reciving_email,text)
#print(f"email has been sent to {reciving_email}")

#but the problem or its not a problem but a better way to do whats on top is what will be below the message. The improvement is







#4.
import smtplib
#from email.message import EmailMessage

#from_email="salmanattout045@gmail.com"
#to_email="martaurbanskaa@gmail.com"
#app_password="khcq vjsz ipst ujok"
#msg = EmailMessage()
#msg["Subject"] = "best way to write messages"
#msg.set_content("you should use this library:'from email.message import EmailMessage' ")
#msg["From"] = from_email
#msg["To"] = to_email


#with (smtplib.SMTP_SSL("smtp.gmail.com",465) as smtp): # with this its better to use than regular SMTP cause we dont have to write stattls and ehlo so its a bit like shortcut
    #smtp.login(from_email, app_password)
    #smtp.send_message(msg)
    #print(f"email has been sent to {to_email}")


#5. best way to do it

import os
import smtplib
from email.message import EmailMessage

# Get credentials from environment variables
sender_email = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_PASSWORD")
receiver_email = os.getenv("RECIPIENT_EMAIL")

# Quick safety check
if not sender_email or not password or not receiver_email:
    print("Error: Missing credentials in environment variables!")
    exit()

msg = EmailMessage()
msg['Subject'] = "How are you doing?"
msg['From'] = sender_email
msg['To'] = receiver_email
msg.set_content("Tomorrow you have PE")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender_email, password)
    server.send_message(msg)

print("Email sent successfully!")