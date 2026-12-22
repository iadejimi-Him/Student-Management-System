
from getpass import getpass

from models.users import (
    create_user,
    get_user_by_username,
    get_user_by_id,
    get_all_users,
    update_user_status,
    count_active_administrators
)

from utils.security import (
    hash_password,
    verify_password
)

from utils.permissions import require_permission


def register_user(current_user):
    """Allow Administrators to create Staff accounts."""

    if not require_permission(current_user, "manage_users"):
        return None

    print("\n===== CREATE STAFF ACCOUNT =====")

    username = input("Enter username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return None

    existing_user = get_user_by_username(username)

    if existing_user is False:
        print("Unable to verify username. Please try again.")
        return None

    if existing_user is not None:
        print("Username already exists.")
        return None

    password = getpass("Enter password: ")
    confirm_password = getpass("Confirm password: ")

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return None

    if password != confirm_password:
        print("Passwords do not match.")
        return None

    password_hash = hash_password(password)

    user_id = create_user(
        username,
        password_hash,
        "Staff"
    )

    if user_id is not None:
        print("\nStaff account created successfully!")
        print("User ID:", user_id)
        print("Role: Staff")
        return user_id

    print("Unable to create Staff account.")
    return None


def login_user():
    """Authenticate a system user securely."""

    print("\n===== USER LOGIN =====")

    username = input("Username: ").strip()
    password = getpass("Password: ")

    if not username or not password:
        print("Username and password are required.")
        return None

    user = get_user_by_username(username)

    if user is False:
        print("Unable to authenticate at this time. Please try again.")
        return None

    if user is None:
        print("Invalid username or password.")
        return None

    user_id, username, password_hash, role, is_active, created_at = user

    # Verify the password before checking account status.
    if not verify_password(password, password_hash):
        print("Invalid username or password.")
        return None

    # Use a generic message to avoid revealing account status.
    if not is_active:
        print("Invalid username or password.")
        return None

    print("\nLogin successful!")
    print("Welcome,", username)
    print("Role:", role)

    return {
        "user_id": user_id,
        "username": username,
        "role": role
    }



def manage_user_accounts(current_user):
    """Allow Administrators to manage system user accounts."""

    if not require_permission(current_user, "manage_users"):
        return None

    while True:

        print("\n================================")
        print("       USER ACCOUNT MANAGEMENT")
        print("================================")
        print("1. View All Registered Users")
        print("2. Activate User Account")
        print("3. Deactivate User Account")
        print("0. Return to Main Menu")
        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Returning to main menu.")
            break

        elif choice == "1":

            users = get_all_users()

            if users is None:
                print("Unable to retrieve user accounts.")
                continue

            if not users:
                print("No user accounts found.")
                continue

            print("\n===== REGISTERED USER ACCOUNTS =====")

            print(
                f"{'ID':<6}"
                f"{'USERNAME':<25}"
                f"{'ROLE':<18}"
                f"{'STATUS':<12}"
            )

            print("-" * 61)

            for user in users:

                user_id, username, role, is_active, created_at = user

                status = "Active" if is_active else "Inactive"

                print(
                    f"{user_id:<6}"
                    f"{username:<25}"
                    f"{role:<18}"
                    f"{status:<12}"
                )

        elif choice in ("2", "3"):

            try:
                user_id = int(input("Enter User ID: ").strip())

            except ValueError:
                print("Please enter a valid numeric User ID.")
                continue

            user = get_user_by_id(user_id)

            if user is None:
                print("User account not found.")
                continue

            target_id, username, role, is_active, created_at = user

            if choice == "2":

                if is_active:
                    print("This account is already active.")
                    continue

                new_status = True
                action = "activate"

            else:

                if not is_active:
                    print("This account is already inactive.")
                    continue

                # Protect the last active Administrator.
                if role == "Administrator":

                    active_admins = count_active_administrators()

                    if active_admins is None:
                        print(
                            "Unable to verify Administrator accounts. "
                            "Operation cancelled."
                        )
                        continue

                    if active_admins <= 1:
                        print(
                            "Operation denied! You cannot deactivate "
                            "the last active Administrator."
                        )
                        continue

                # Prevent self-deactivation.
                if target_id == current_user["user_id"]:
                    print("You cannot deactivate your own account.")
                    continue

                new_status = False
                action = "deactivate"

            print("\n===== CONFIRM ACCOUNT ACTION =====")
            print("Username:", username)
            print("Role:", role)
            print("Action:", action.capitalize())

            confirmation = input(
                f"Are you sure you want to {action} this account? (Y/N): "
            ).strip().lower()

            if confirmation != "y":
                print("Operation cancelled.")
                continue

            success = update_user_status(target_id, new_status)

            if success:
                print(
                    f"\nUser account '{username}' "
                    f"successfully {action}d."
                )
            else:
                print("Unable to update user account status.")

        else:
            print("Invalid choice. Please try again.")

        input("\nPress Enter to continue...")
