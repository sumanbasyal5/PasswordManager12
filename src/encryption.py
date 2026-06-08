from cryptography.fernet import Fernet
import os

KEY_FILE = "data/secret.key"

def generate_key():
    os.makedirs("data", exist_ok = True)

    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as file:
            file.write(key)

def load_key():
    with open(KEY_FILE, "rb") as file:
        return file.read()
    
def encrypt_password(password):
    generate_key()
    key = load_key()
    fernet = Fernet(key)
    return fernet.encrypt(password.encode()).decode()

def decrypt_password(encrypted_password):
    key =load_key()
    fernet = Fernet(key)
    return fernet.decrypt(encrypted_password.encode()).decode()