from getpass import getpass

from models.users import administrator_exists, create_user
from utils.security import hash_password


def setup_admin():
    """Create the first Administrator account."""

    print("\n===== INITIAL ADMINISTRATOR SETUP =====")

    if administrator_exists():
        print("An Administrator account already exists.")
        print("Initial setup is not permitted.")
        return

    username = input("Enter Administrator username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return

    password = getpass("Enter password: ")
    confirm_password = getpass("Confirm password: ")

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return

    if password != confirm_password:
        print("Passwords do not match.")
        return

    password_hash = hash_password(password)

    user_id = create_user(
        username,
        password_hash,
        "Administrator"
    )

    if user_id is not None:
        print("\nAdministrator account created successfully!")
        print("User ID:", user_id)
    else:
        print("Administrator account creation failed.")


if __name__ == "__main__":
    setup_admin()