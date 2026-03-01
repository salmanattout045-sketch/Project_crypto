import os

# Load emails and password from environment
sender = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_PASSWORD")
recipient = os.getenv("RECIPIENT_EMAIL")

# Check sender
if sender:
    print("Sender email is set:", sender)
else:
    print("Sender email NOT set!")

# Check recipient
if recipient:
    print("Recipient email is set:", recipient)
else:
    print("Recipient email NOT set!")

# Check password length (safe, don’t print actual password)
if password:
    print("Password is set. Length:", len(password))
else:
    print("Password NOT set!")