import getpass
import hashlib

USERNAME = "admin"

# SHA-256 hash of "admin123"
STORED_PASSWORD_HASH = hashlib.sha256("admin123".encode()).hexdigest()

username = input("Username: ")
password = getpass.getpass("Password: ")

entered_hash = hashlib.sha256(password.encode()).hexdigest()

if username == USERNAME and entered_hash == STORED_PASSWORD_HASH:
    print("Login Successful")
else:
    print("Invalid Credentials")