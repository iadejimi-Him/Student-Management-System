from models.enrollments import (
    get_all_enrollments,
    add_enrollment,
    get_enrollment_by_id,
    update_enrollment,
    delete_enrollment
)

from models.student import get_student_by_id
from models.courses import get_course_by_id



def view_all_enrollments():

    print("\n===== ALL STUDENT ENROLLMENTS =====")

    enrollments = get_all_enrollments()

    if enrollments is None:
        print("Unable to retrieve enrollment records.")
        return

    if not enrollments:
        print("No enrollment records found.")
        return

    print("-" * 125)

    print(
        f"{'ID':<6}"
        f"{'STUDENT NUMBER':<20}"
        f"{'STUDENT NAME':<25}"
        f"{'COURSE CODE':<15}"
        f"{'COURSE NAME':<35}"
        f"{'ACADEMIC YEAR':<15}"
        f"{'SEMESTER':<12}"
    )

    print("-" * 125)

    for enrollment in enrollments:

        student_name = f"{enrollment[5]} {enrollment[6]}"

        print(
            f"{enrollment[0]:<6}"
            f"{enrollment[4]:<20}"
            f"{student_name:<25}"
            f"{enrollment[8]:<15}"
            f"{enrollment[9]:<35}"
            f"{enrollment[1]:<15}"
            f"{enrollment[2]:<12}"
        )

    print("-" * 125)

    print(f"Total Enrollments: {len(enrollments)}")



def register_student_for_course():

    print("\n===== REGISTER STUDENT FOR COURSE =====")

    academic_year = input(
        "Enter academic year (YYYY/YYYY): "
    ).strip()

    semester = input(
        "Enter semester (First/Second/Summer): "
    ).strip().title()

    student_id = input("Enter student ID: ").strip()
    course_id = input("Enter course ID: ").strip()

    # Validate required fields
    if not academic_year or not semester or not student_id or not course_id:
        print("All fields are required.")
        return

    # Validate academic year format
    try:
        start_year, end_year = academic_year.split("/")

        if (
            len(start_year) != 4
            or len(end_year) != 4
            or not start_year.isdigit()
            or not end_year.isdigit()
            or int(end_year) != int(start_year) + 1
        ):
            print("Invalid academic year. Example: 2026/2027.")
            return

    except ValueError:
        print("Invalid academic year format. Example: 2026/2027.")
        return

    # Validate semester
    if semester not in ("First", "Second", "Summer"):
        print("Invalid semester. Choose First, Second or Summer.")
        return

    # Validate numeric IDs
    try:
        student_id = int(student_id)
        course_id = int(course_id)

        if student_id <= 0 or course_id <= 0:
            print("Student ID and Course ID must be positive numbers.")
            return

    except ValueError:
        print("Student ID and Course ID must be numbers.")
        return

    # Check whether the student exists
    student = get_student_by_id(student_id)

    if student is None:
        print("No student found with that ID.")
        return

    # Check whether the course exists
    course = get_course_by_id(course_id)

    if course is None:
        print("No course found with that ID.")
        return

    # Display enrollment details before registration
    print("\n===== ENROLLMENT DETAILS =====")
    print("Student:", student[1], "-", student[2], student[3])
    print("Course:", course[1], "-", course[2])
    print("Academic Year:", academic_year)
    print("Semester:", semester)

    confirmation = input(
        "\nConfirm this enrollment? (Y/N): "
    ).strip().upper()

    if confirmation != "Y":
        print("Enrollment registration cancelled.")
        return

    # Register student for course
    enrollment_id = add_enrollment(
        academic_year,
        semester,
        student_id,
        course_id
    )

    if enrollment_id is not None:
        print("\nStudent enrolled successfully!")
        print("Generated Enrollment ID:", enrollment_id)

    else:
        print("\nEnrollment registration failed.")

def search_enrollment():

    print("\n===== SEARCH ENROLLMENT =====")

    enrollment_id = input("Enter enrollment ID: ").strip()

    if not enrollment_id.isdigit() or int(enrollment_id) <= 0:
        print("Invalid enrollment ID. Please enter a positive number.")
        return

    enrollment = get_enrollment_by_id(int(enrollment_id))

    if enrollment is None:
        print("Enrollment not found.")
        return

    print("\n===== ENROLLMENT DETAILS =====")
    print(f"Enrollment ID: {enrollment[0]}")
    print(f"Academic Year: {enrollment[1]}")
    print(f"Semester: {enrollment[2]}")
    print(f"Student: {enrollment[4]} - {enrollment[5]} {enrollment[6]}")
    print(f"Course: {enrollment[8]} - {enrollment[9]}")



def update_enrollment_information():

    print("\n===== UPDATE ENROLLMENT =====")

    enrollment_id = input("Enter enrollment ID: ").strip()

    if not enrollment_id.isdigit() or int(enrollment_id) <= 0:
        print("Invalid enrollment ID. Please enter a positive number.")
        return

    enrollment_id = int(enrollment_id)

    # Retrieve existing enrollment
    enrollment = get_enrollment_by_id(enrollment_id)

    if enrollment is None:
        print("Enrollment not found.")
        return

    # Display current information
    print("\n===== CURRENT ENROLLMENT DETAILS =====")
    print(f"Enrollment ID: {enrollment[0]}")
    print(f"Academic Year: {enrollment[1]}")
    print(f"Semester: {enrollment[2]}")
    print(f"Student: {enrollment[4]} - {enrollment[5]} {enrollment[6]}")
    print(f"Course: {enrollment[8]} - {enrollment[9]}")

    print("\nPress Enter to retain the current value.")

    # Collect updated information
    academic_year = input(
        f"Academic Year [{enrollment[1]}]: "
    ).strip()

    semester = input(
        f"Semester [{enrollment[2]}]: "
    ).strip()

    student_id = input(
        f"Student ID [{enrollment[3]}]: "
    ).strip()

    course_id = input(
        f"Course ID [{enrollment[7]}]: "
    ).strip()

    # Retain existing values when input is empty
    if not academic_year:
        academic_year = enrollment[1]

    if not semester:
        semester = enrollment[2]
    else:
        semester = semester.title()

    if not student_id:
        student_id = enrollment[3]

    if not course_id:
        course_id = enrollment[7]

    # Validate academic year
    try:
        start_year, end_year = academic_year.split("/")

        if (
            len(start_year) != 4
            or len(end_year) != 4
            or not start_year.isdigit()
            or not end_year.isdigit()
            or int(end_year) != int(start_year) + 1
        ):
            print("Invalid academic year. Example: 2026/2027.")
            return

    except ValueError:
        print("Invalid academic year format. Example: 2026/2027.")
        return

    # Validate semester
    if semester not in ("First", "Second", "Summer"):
        print("Invalid semester. Choose First, Second or Summer.")
        return

    # Validate student and course IDs
    try:
        student_id = int(student_id)
        course_id = int(course_id)

        if student_id <= 0 or course_id <= 0:
            print("Student ID and Course ID must be positive numbers.")
            return

    except ValueError:
        print("Student ID and Course ID must be numbers.")
        return

    # Verify student exists
    student = get_student_by_id(student_id)

    if student is None:
        print("No student found with that ID.")
        return

    # Verify course exists
    course = get_course_by_id(course_id)

    if course is None:
        print("No course found with that ID.")
        return

    # Display proposed changes
    print("\n===== UPDATED ENROLLMENT DETAILS =====")
    print("Student:", student[1], "-", student[2], student[3])
    print("Course:", course[1], "-", course[2])
    print("Academic Year:", academic_year)
    print("Semester:", semester)

    confirmation = input(
        "\nConfirm these changes? (Y/N): "
    ).strip().upper()

    if confirmation != "Y":
        print("Enrollment update cancelled.")
        return

    # Update enrollment
    success = update_enrollment(
        enrollment_id,
        academic_year,
        semester,
        student_id,
        course_id
    )

    if success:
        print("Enrollment updated successfully.")
    else:
        print("Enrollment update failed.")


def delete_enrollment_record():

    print("\n===== DELETE ENROLLMENT =====")

    enrollment_id = input("Enter enrollment ID: ").strip()

    # Validate enrollment ID
    if not enrollment_id.isdigit() or int(enrollment_id) <= 0:
        print("Invalid enrollment ID. Please enter a positive number.")
        return

    enrollment_id = int(enrollment_id)

    # Retrieve enrollment
    enrollment = get_enrollment_by_id(enrollment_id)

    if enrollment is None:
        print("Enrollment not found.")
        return

    # Display enrollment details
    print("\n===== ENROLLMENT DETAILS =====")
    print(f"Enrollment ID: {enrollment[0]}")
    print(f"Academic Year: {enrollment[1]}")
    print(f"Semester: {enrollment[2]}")
    print(f"Student: {enrollment[4]} - {enrollment[5]} {enrollment[6]}")
    print(f"Course: {enrollment[8]} - {enrollment[9]}")

    # Confirm deletion
    confirmation = input(
        "\nAre you sure you want to delete this enrollment? (Y/N): "
    ).strip().upper()

    if confirmation != "Y":
        print("Enrollment deletion cancelled.")
        return

    # Delete enrollment
    success = delete_enrollment(enrollment_id)

    if success:
        print("Enrollment deleted successfully.")
    else:
        print("Enrollment deletion failed.")



def manage_enrollments():

    while True:

        print("\n========== ENROLLMENT MANAGEMENT ==========")
        print("1. View All Enrollments")
        print("2. Register Student for Course")
        print("3. Search Enrollment")
        print("4. Update Enrollment")
        print("5. Delete Enrollment")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            view_all_enrollments()

        elif choice == "2":
            register_student_for_course()

        elif choice == "3":
            search_enrollment()

        elif choice == "4":
            update_enrollment_information()

        elif choice == "5":
            delete_enrollment_record()

        elif choice == "0":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Please select a valid option.")
