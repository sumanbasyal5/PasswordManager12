import json
import os

PASSWORD_FILE = "data/passwords.json"
USER_FILE = "data/users.json"

def initialize_files():
    os.makedirs("data", exist_ok = True)

    if not os.path.exists(PASSWORD_FILE):
        with open(PASSWORD_FILE, "w") as file:
            json.dump([], file)

    if not os.path.exists(USER_FILE):
        with open(USER_FILE, "w") as file:
            json.dump({}, file)

def read_passwords():
    with open(PASSWORD_FILE, "r") as file:
        return json.load(file)


def write_passwords(passwords):
    with open(PASSWORD_FILE, "w") as file:
        json.dump(passwords, file, indent=4)


def read_user():
    with open(USER_FILE, "r") as file:
        return json.load(file)


def write_user(user):
    with open(USER_FILE, "w") as file:
        json.dump(user, file, indent=4)