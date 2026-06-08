from storage import initialize_files, read_passwords, write_passwords
from auth import register_user, login
from encryption import encrypt_password, decrypt_password
from clipboard_utils import copy_to_clipboard


def get_next_id(passwords):
    if not passwords:
        return 1

    return max(item["id"] for item in passwords) + 1


def add_password():
    passwords = read_passwords()

    system_name = input("System name: ")
    url = input("URL: ")
    username = input("Username: ")
    password = input("Password: ")

    encrypted_password = encrypt_password(password)

    new_entry = {
        "id": get_next_id(passwords),
        "system_name": system_name,
        "url": url,
        "username": username,
        "password": encrypted_password
    }

    passwords.append(new_entry)
    write_passwords(passwords)

    print("Password saved successfully!")


def view_passwords():
    passwords = read_passwords()

    if not passwords:
        print("No passwords saved.")
        return

    for item in passwords:
        print("----------------------------")
        print(f"ID: {item['id']}")
        print(f"System: {item['system_name']}")
        print(f"URL: {item['url']}")
        print(f"Username: {item['username']}")
        print("Password: ********")


def edit_password():
    passwords = read_passwords()
    view_passwords()

    try:
        entry_id = int(input("Enter ID to edit: "))
    except ValueError:
        print("Invalid ID.")
        return

    for item in passwords:
        if item["id"] == entry_id:
            item["system_name"] = input("New system name: ")
            item["url"] = input("New URL: ")
            item["username"] = input("New username: ")
            new_password = input("New password: ")

            item["password"] = encrypt_password(new_password)

            write_passwords(passwords)
            print("Password updated successfully!")
            return

    print("ID not found.")


def delete_password():
    passwords = read_passwords()
    view_passwords()

    try:
        entry_id = int(input("Enter ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    updated_passwords = [
        item for item in passwords
        if item["id"] != entry_id
    ]

    if len(updated_passwords) == len(passwords):
        print("ID not found.")
        return

    write_passwords(updated_passwords)
    print("Password deleted successfully!")


def copy_password():
    passwords = read_passwords()
    view_passwords()

    try:
        entry_id = int(input("Enter ID to copy password: "))
    except ValueError:
        print("Invalid ID.")
        return

    for item in passwords:
        if item["id"] == entry_id:
            decrypted_password = decrypt_password(item["password"])
            copy_to_clipboard(decrypted_password)
            return

    print("ID not found.")


def menu():
    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Add password")
        print("2. View passwords")
        print("3. Edit password")
        print("4. Delete password")
        print("5. Copy password")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            edit_password()
        elif choice == "4":
            delete_password()
        elif choice == "5":
            copy_password()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


def main():
    initialize_files()
    register_user()

    if login():
        print("Login successful!")
        menu()
    else:
        print("Invalid username or password.")


if __name__ == "__main__":
    main()