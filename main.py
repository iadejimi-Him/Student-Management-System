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



def display_menu():
    print("\n================================")
    print("      STUDENT MANAGEMENT SYSTEM")
    print("===================")


    print("1. Register New Student")
    print("2. View All Students")
    print("3. Search for Student")
    print("4. Update Student Information")
    print("5. Delete Student")
    print("6. Manage Departments")
    print("7. Manage Courses")
    print("8. Manage Enrollments")
    print("9. Generate Student Reports")
    print("10. Manage Results")
    print("0. Exit Application")

    print("=======================")

def main():
    while True:

        os.system("cls") # this clear the terminal output


        display_menu()

        choice = input("Enter your choice: ").strip()



        if choice == "1":
            register_new_student()

        elif choice == "2":
            view_all_students()

        elif choice == "3":
            search_for_student()

        elif choice == "4":
            update_student_information()

        elif choice == "5":
            delete_student_record()

        elif choice == "6":
            manage_departments()

        elif choice == "7":
            manage_courses()

        elif choice == "8":
            manage_enrollments()

        elif choice == "9":
            generate_reports()

        elif choice == "10":
            results_menu()

        elif choice == "0":
            print("Thank you for using the Student Management System")

            break


        else:
            print("Invalid choice. Please try again.")


        input("\n press Enter to continue...")


if __name__ == "__main__":
    main()
