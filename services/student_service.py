from datetime import datetime

from models.student import (
    register_student,
    get_all_students,
    search_student,
    update_student,
    delete_student
)

def register_new_student():

    print("\n===== REGISTER NEW STUDENT =====")


    student_number = input("Enter student number: ").strip()
    first_name = input("Enter first name: ").strip()
    last_name = input("Enter last name: ").strip()
    email = input("Enter email (optional): ").strip() or None


    department_id = input("Enter department ID: ").strip()
    gender = input("Enter gender (Male/Female/Other): ").strip()
    date_of_birth = input("Enter date of birth (YYYY-MM-DD): ").strip() or None


    if not student_number or not first_name or not last_name or not department_id:
        print("student number, first name, last name and department are required")
        return


    if gender and gender not in ("Male", "Female", "Other"):
        print("Invalid gender. Choose Male, Female, Other.")
        return

    if date_of_birth:
       try:
        datetime.strptime(date_of_birth, "%Y-%m-%d")
       except ValueError:
        print("Invalid date of birth. Use YYYY-MM-DD format.")
        return

    try:
       department_id = int(department_id)

       if department_id <= 0:
           print("Department ID must be a positive number.")
           return

    except ValueError:
        print("Department ID must be a number.")
        return

    student_id = register_student(
        student_number,
        first_name,
        last_name,
        email,
        department_id,
        gender or None,
        date_of_birth
)

    if student_id is not None:
        print("\nStudent registered successfully!")
        print("Generated Student ID:", student_id)
    else:
        print("\nStudent registration was unsuccessful.")


def view_all_students():

    print("\n===== ALL REGISTERED STUDENTS =====")

    students = get_all_students()

    if not students:
        print("No student records found.")
        return

    print("-" * 100)
    print(f"{'ID':<5} {'STUDENT NUMBER':<20} {'FIRST NAME':<15} {'LAST NAME':<30}")
    print("-" * 100)


    for student in students:
        print(
            f"{student[0]:<5}"
            f"{student[1]:<20}"
            f"{student[2]:<15}"
            f"{student[3]:<15}"
            f"{str(student[4] or 'N/A'):<30}"
        )

    print("-" * 100)

    print(f"Total Students: {len(students)}")


def  search_for_student():

    print("\n===== SEARCH FOR STUDENT =====")

    student_number = input("Enter student number: ").strip()

    if not student_number:
        print("Student number cannot be empty.")
        return

    student = search_student(student_number)




    if student is None:
        print("No student found with that student number")
        return

    print("\n===== STUDENT SEARCH RESULT =====")


    print("Student ID:", student[0])
    print("Student Number:", student[1])
    print("First Name:", student[2])
    print("Last Name:", student[3])
    print("Email:", student[4] or "N/A")
    print("Department ID:", student[5])
    print("Gender:", student[6] or "N/A")
    print("Date of Birth:", student[7] or "N/A")


def update_student_information():

    print("\n===== UPDATE STUDENT INFORMATION =====")

    student_number = input("Enter student number: ").strip()

    if not student_number:
        print("Student number cannot be empty.")
        return

    # Check wether the student exists
    student = search_student(student_number)

    if student is None:
        print("No student found with that student number.")
        return

    print("\n===== CURRENT STUDENT DETAILS=====")
    print("1. First Name:", student[2])
    print("2. Last Name:", student[3])
    print("3. Email:", student[4] or "N/A")
    print("4. Department ID:", student[5])
    print("5. Gender:", student[6] or "N/A")
    print("6. Date of Birth:", student[7] or "N/A")

    print("\nWhich information would you like to update?")
    print("1. First Name")
    print("2. Last Name")
    print("3. Email")
    print("4. Department ID")
    print("5. Gender")
    print("6. Date of Birth")

    choice = input("Enter your choice: ").strip()

    fields = {
        "1": "first_name",
        "2": "last_name",
        "3": "email",
        "4": "department_id",
        "5": "gender",
        "6": "date_of_birth"
    }

    if choice not in fields:
        print("Invalid choice.")
        return

    field = fields[choice]

    new_value = input("Enter the new value: ").strip()

    if not new_value and field not in ("email", "date_of_birth"):
        print("This field cannot be empty.")
        return

    if field == "department_id":
        try:
           new_value = int(new_value)

           if new_value <= 0:
              print("Department ID must be a positive number.")
              return

        except ValueError:
              print("Department ID must be a number.")
              return

    if field == "gender" and new_value not in ("Male", "Female", "Other"):
        print("Invalid gender. Choose Male, Female or Other.")
        return

    if field == "date_of_birth" and new_value:
        try:
            datetime.strptime(new_value, "%Y-%m-%d")
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD format.")
            return

    if field in ("email", "date_of_birth") and not new_value:
        new_value = None

    result = update_student(student_number, field, new_value)

    if result:
        print("\nStudent details updated successfully.")

        updated_student = search_student(student_number)

        if updated_student is not None:
            print("\n===== UPDATED STUDENT DETAILS =====")
            print("First Name:", updated_student[2])
            print("Last Name:", updated_student[3])
            print("Email:", updated_student[4] or "N/A")
            print("Department ID:", updated_student[5])
            print("Gender:", updated_student[6] or "N/A")
            print("Date of Birth:", updated_student[7] or "N/A")
        else:
            print("Unable to retrieve the updated student details.")
    else:
        print("Student information could not be updated.")

def delete_student_record():


    print("\n===== DELETE STUDENT RECORD =====")

    student_number = input("Enter student number: ").strip()

    if not student_number:
        print("Student number cannot be empty.")
        return

    # Check wether the student exists
    student = search_student(student_number)

    if student is None:
        print("No student found with that student number.")
        return

    # Display student details before deletion
    print("\n===== STUDENT DETAILS =====")
    print("Student ID:", student[0])
    print("Student Number:", student[1])
    print("First Name:", student[2])
    print("Last Name:", student[3])
    print("Email:", student[4] or "N/A")
    print("Department ID:", student[5])
    print("Gender:", student[6] or "N/A")
    print("Date of Birth:", student[7] or "N/A")

    # Request confirmation
    confirmation = input(
        "\nAre you sure you want to delete this student? (Y/N): "
    ).strip().upper()

    if confirmation != "Y":
        print("Student deletion cancelled.")
        return

    # Delete student record
    result = delete_student(student_number)

    if result:
        print("Student record has been deleted.")
    else:
        print("Unable to delete student record.")
