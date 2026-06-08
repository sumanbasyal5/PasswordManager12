import bcrypt
from storage import read_user, write_user


def register_user():
    user = read_user()

    if user:
        return

    print("No master user found. Create one now.")

    username = input("Create username: ")
    password = input("Create master password: ")

    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    user_data = {
        "username": username,
        "password": hashed_password.decode()
    }

    write_user(user_data)

    print("Master user created successfully!")


def login():
    user = read_user()

    print("\nLogin Required")
    username = input("Username: ")
    password = input("Password: ")

    if username != user["username"]:
        return False

    return bcrypt.checkpw(
        password.encode(),
        user["password"].encode()
    )