from cryptography.fernet import Fernet
import os

KEY_FILE = "keys/aes.key"

if not os.path.exists(KEY_FILE):

    os.makedirs("keys", exist_ok=True)

    with open(KEY_FILE, "wb") as f:
        f.write(Fernet.generate_key())

with open(KEY_FILE, "rb") as f:
    SECRET_KEY = f.read()

cipher = Fernet(SECRET_KEY)


def encrypt_data(text):

    return cipher.encrypt(
        text.encode()
    ).decode()


def decrypt_data(text):

    return cipher.decrypt(
        text.encode()
    ).decode()