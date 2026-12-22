
# ===============================
# STUDENT MANAGEMENT SYSTEM
# ===============================

import os

from services.student_service import (
    register_new_student,
    view_all_students,
    search_for_student,
    update_student_information,
    delete_student_record
)

from services.department_service import manage_departments
from services.course_service import manage_courses
from services.enrollment_service import manage_enrollments
from services.reports_service import generate_reports
from services.results_service import results_menu

from services.auth_service import (
    login_user,
    register_user,
    manage_user_accounts
)

from utils.permissions import (
    has_permission,
    require_permission
)


def clear_screen():
    """Clear the terminal screen."""

    os.system("cls" if os.name == "nt" else "clear")


def display_menu(current_user):
    """Display menu options based on user permissions."""

    print("\n================================")
    print("      STUDENT MANAGEMENT SYSTEM")
    print("================================")

    print("Logged in as:", current_user["username"])
    print("Role:", current_user["role"])

    print("--------------------------------")

    menu_items = [
        ("1", "Register New Student", "register_student"),
        ("2", "View All Students", "view_students"),
        ("3", "Search for Student", "search_student"),
        ("4", "Update Student Information", "update_student"),
        ("5", "Delete Student", "delete_student"),
        ("6", "Manage Departments", "manage_departments"),
        ("7", "Manage Courses", "manage_courses"),
        ("8", "Manage Enrollments", "manage_enrollments"),
        ("9", "Generate Student Reports", "generate_reports"),
        ("10", "Manage Results", "manage_results"),
        ("11", "Create Staff Account", "manage_users"),
        ("12", "Manage User Accounts", "manage_users")
    ]

    for choice, description, permission in menu_items:

        if has_permission(current_user, permission):
            print(f"{choice}. {description}")

    print("--------------------------------")
    print("0. Logout")
    print("99. Exit Application")
    print("================================")


def main():
    """Run the authenticated Student Management System."""

    while True:

        clear_screen()

        print("\n================================")
        print("      STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("Please log in to continue.")

        current_user = login_user()

        if current_user is None:

            retry = input(
                "\nPress Enter to try login again or type Q to quit: "
            ).strip().lower()

            if retry == "q":
                print("Application closed.")
                break

            continue

        # Available application operations and their permissions.
        actions = {
            "1": ("register_student", register_new_student),
            "2": ("view_students", view_all_students),
            "3": ("search_student", search_for_student),
            "4": ("update_student", update_student_information),
            "5": ("delete_student", delete_student_record),
            "6": ("manage_departments", manage_departments),
            "7": ("manage_courses", manage_courses),
            "8": ("manage_enrollments", manage_enrollments),
            "9": ("generate_reports", generate_reports),
            "10": ("manage_results", results_menu),
            "11": ("manage_users", lambda: register_user(current_user)),
            "12": ("manage_users", lambda: manage_user_accounts(current_user))
        }

        # Authenticated user session.
        while True:

            clear_screen()

            display_menu(current_user)

            choice = input("Enter your choice: ").strip()

            if choice == "0":
                print("\nYou have been logged out.")
                input("Press Enter to continue...")
                break

            elif choice == "99":
                print("\nThank you for using the Student Management System.")
                return

            elif choice in actions:

                permission, action = actions[choice]

                if require_permission(current_user, permission):
                    action()

            else:
                print("\nInvalid choice. Please try again.")

            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
