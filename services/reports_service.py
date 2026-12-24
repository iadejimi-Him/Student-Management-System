
from models.reports import (
    get_student_statistics,
    get_students_per_department,
    get_courses_per_department,
    get_enrollment_statistics,
    get_academic_performance_report
)


def display_general_statistics():
    """Display general statistics about the institution."""

    statistics = get_student_statistics()

    if statistics is None:
        print("Unable to retrieve general statistics.")
        return

    print("\n===== GENERAL STATISTICS =====")
    print(f"Total Students: {statistics[0]}")
    print(f"Total Departments: {statistics[1]}")
    print(f"Total Courses: {statistics[2]}")
    print(f"Total Enrollments: {statistics[3]}")


def display_students_per_department():
    """Display the number of students in each department."""

    statistics = get_students_per_department()

    if statistics is None:
        print("Unable to retrieve student statistics.")
        return

    print("\n===== STUDENTS PER DEPARTMENT =====")

    for department in statistics:
        print(f"{department[0]}: {department[1]} students")



def display_courses_per_department():
    """Display the number of courses in each department."""

    statistics = get_courses_per_department()

    if statistics is None:
        print("Unable to retrieve course statistics.")
        return

    print("\n===== COURSES PER DEPARTMENT =====")

    for department in statistics:
        course_count = department[1]
        label = "course" if course_count == 1 else "courses"

        print(f"{department[0]}: {course_count} {label}")



def display_enrollment_statistics():
    """Display enrollment totals by academic year and semester."""

    statistics = get_enrollment_statistics()

    if statistics is None:
        print("Unable to retrieve enrollment statistics.")
        return

    print("\n===== ENROLLMENT STATISTICS =====")

    for record in statistics:
        print(
            f"Academic Year: {record[0]} | "
            f"Semester: {record[1]} | "
            f"Total Enrollments: {record[2]}"
        )


def display_academic_performance():
    """Display students' academic performance."""

    records = get_academic_performance_report()

    if records is None:
        print("Unable to retrieve academic performance records.")
        return

    print("\n===== ACADEMIC PERFORMANCE REPORT =====")

    for record in records:
        print("\n----------------------------------------")
        print(f"Student Number: {record[0]}")
        print(f"Student Name: {record[1]} {record[2]}")
        print(f"Department: {record[3]}")
        print(f"Course: {record[4]} - {record[5]}")
        print(f"Academic Year: {record[6]}")
        print(f"Semester: {record[7]}")
        print(f"CA Score: {record[8]}")
        print(f"Exam Score: {record[9]}")
        print(f"Total Score: {record[10]}")

    print("\n----------------------------------------")
    print(f"Total Result Records: {len(records)}")


def generate_reports():
    """Display the reports submenu and handle user selections."""

    while True:
        print("\n===== STUDENT REPORTS =====")
        print("1. General Statistics")
        print("2. Students per Department")
        print("3. Courses per Department")
        print("4. Enrollment Statistics")
        print("5. Academic Performance Report")
        print("0. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_general_statistics()

        elif choice == "2":
            display_students_per_department()

        elif choice == "3":
            display_courses_per_department()

        elif choice == "4":
            display_enrollment_statistics()

        elif choice == "5":
            display_academic_performance()

        elif choice == "0":
            break

        else:
            print("Invalid choice. Please try again.")

        input("\nPress Enter to continue...")
