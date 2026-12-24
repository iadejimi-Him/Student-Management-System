from models.courses import (
    get_all_courses,
    add_course,
    get_course_by_id,
    update_course,
    delete_course
)

from models.departments import get_department_by_id

def view_all_courses():

    print("\n===== ALL COURSES =====")

    courses = get_all_courses()

    if courses is None:
        print("Unable to retrieve courses.")
        return

    if not courses:
        print("No courses found.")
        return

    print("-" * 105)

    print(
        f"{'ID':<6}"
        f"{'CODE':<12}"
        f"{'COURSE NAME':<42}"
        f"{'UNIT':<8}"
        f"{'DEPT ID':<10}"
        f"{'DEPARTMENT':<30}"
    )

    print("-" * 105)

    for course in courses:

        course_id, course_code, course_name, course_unit, department_id, department_name = course

        print(
            f"{course_id:<6}"
            f"{course_code:<12}"
            f"{course_name:<42}"
            f"{course_unit:<8}"
            f"{department_id:<10}"
            f"{department_name:<30}"
        )

    print("-" * 105)
    print(f"Total Courses: {len(courses)}")


def register_course():

    print("\n===== REGISTER NEW COURSE =====")

    # Collect course code
    course_code = input("Enter course code: ").strip().upper()

    if not course_code:
        print("Course code cannot be empty.")
        return

    if len(course_code) > 10:
        print("Course code cannot exceed 10 characters.")
        return

    # Collect course name
    course_name = input("Enter course name: ").strip()

    if not course_name:
        print("Course name cannot be empty.")
        return

    if len(course_name) > 50:
        print("Course name cannot exceed 50 characters.")
        return

    # Collect course unit
    course_unit = input("Enter course unit (1-6): ").strip()

    if not course_unit.isdigit():
        print("Course unit must be a number.")
        return

    course_unit = int(course_unit)

    if course_unit < 1 or course_unit > 6:
        print("Course unit must be between 1 and 6.")
        return

    # Collect department ID
    department_id = input("Enter department ID: ").strip()

    if not department_id.isdigit():
        print("Department ID must be a number.")
        return

    department_id = int(department_id)

    # Verify department exists

        # Verify department exists
    department = get_department_by_id(department_id)

    if department is None:
        print("Department not found.")
        return

    # Register course
    course_id = add_course(
        course_code,
        course_name,
        course_unit,
        department_id
    )

    if course_id is not None:
        print("\nCourse registered successfully!")
        print(f"Generated Course ID: {course_id}")
    else:
        print("Course registration failed.")

def search_course():

    print("\n===== SEARCH COURSE =====")

    course_id = input("Enter course ID: ").strip()

    if not course_id.isdigit():
        print("Course ID must be a number.")
        return

    course_id = int(course_id)

    course = get_course_by_id(course_id)

    if course is None:
        print("Course not found.")
        return

    (
        course_id,
        course_code,
        course_name,
        course_unit,
        department_id,
        department_name
    ) = course

    print("\nCourse found successfully!")
    print("-" * 45)
    print(f"Course ID:       {course_id}")
    print(f"Course Code:     {course_code}")
    print(f"Course Name:     {course_name}")
    print(f"Course Unit:     {course_unit}")
    print(f"Department ID:   {department_id}")
    print(f"Department Name: {department_name}")
    print("-" * 45)


def update_course_information():

    print("\n===== UPDATE COURSE INFORMATION =====")

    course_id = input("Enter course ID: ").strip()

    if not course_id.isdigit():
        print("Course ID must be a number.")
        return

    course_id = int(course_id)

    # Retrieve existing course
    course = get_course_by_id(course_id)

    if course is None:
        print("Course not found.")
        return

    (
        course_id,
        old_code,
        old_name,
        old_unit,
        old_department_id,
        old_department_name
    ) = course

    print("\nCurrent Course Details")
    print(f"Course Code: {old_code}")
    print(f"Course Name: {old_name}")
    print(f"Course Unit: {old_unit}")
    print(f"Department: {old_department_name}")

    print("\nEnter new details (press Enter to keep current value).")

    course_code = input(f"New course code [{old_code}]: ").strip()
    if not course_code:
        course_code = old_code
    else:
        course_code = course_code.upper()

    if len(course_code) > 10:
        print("Course code cannot exceed 10 characters.")
        return

    course_name = input(f"New course name [{old_name}]: ").strip()
    if not course_name:
        course_name = old_name

    if len(course_name) > 50:
        print("Course name cannot exceed 50 characters.")
        return

    course_unit = input(f"New course unit [{old_unit}]: ").strip()

    if not course_unit:
        course_unit = old_unit
    elif not course_unit.isdigit():
        print("Course unit must be a number.")
        return
    else:
        course_unit = int(course_unit)

    if course_unit < 1 or course_unit > 6:
        print("Course unit must be between 1 and 6.")
        return

    department_id = input(
        f"New department ID [{old_department_id}]: "
    ).strip()

    if not department_id:
        department_id = old_department_id
    elif not department_id.isdigit():
        print("Department ID must be a number.")
        return
    else:
        department_id = int(department_id)

    # Verify department exists

    if department_id != old_department_id:
        department = get_department_by_id(department_id)

        if department is None:
            print("Department not found.")
            return
    print("\nUpdated Course Details")
    print(f"Course Code: {course_code}")
    print(f"Course Name: {course_name}")
    print(f"Course Unit: {course_unit}")
    print(f"Department ID: {department_id}")

    confirmation = input(
        "\nAre you sure you want to update this course? (Y/N): "
    ).strip().upper()

    if confirmation != "Y":
        print("Course update cancelled.")
        return

    success = update_course(
        course_id,
        course_code,
        course_name,
        course_unit,
        department_id
    )

    if success:
        print("Course information updated successfully!")
    else:
        print("Course update failed.")


def delete_course_record():

    print("\n===== DELETE COURSE =====")

    course_id = input("Enter course ID: ").strip()

    if not course_id.isdigit():
        print("Course ID must be a number.")
        return

    course_id = int(course_id)

    # Retrieve course details
    course = get_course_by_id(course_id)

    if course is None:
        print("Course not found.")
        return

    (
        course_id,
        course_code,
        course_name,
        course_unit,
        department_id,
        department_name
    ) = course

    print("\nCourse Details")
    print("-" * 45)
    print(f"Course ID:       {course_id}")
    print(f"Course Code:     {course_code}")
    print(f"Course Name:     {course_name}")
    print(f"Course Unit:     {course_unit}")
    print(f"Department:      {department_name}")
    print("-" * 45)

    confirmation = input(
        "\nAre you sure you want to delete this course? (Y/N): "
    ).strip().upper()

    if confirmation != "Y":
        print("Course deletion cancelled.")
        return

    success = delete_course(course_id)

    if success:
        print("Course deleted successfully!")
    else:
        print(
            "Course deletion failed. "
            "The course may have existing enrollment records."
        )


def manage_courses():

    while True:

        print("\n========== COURSE MANAGEMENT ==========")
        print("1. View All Courses")
        print("2. Register New Course")
        print("3. Search Course")
        print("4. Update Course Information")
        print("5. Delete Course")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            view_all_courses()

        elif choice == "2":
            register_course()

        elif choice == "3":
            search_course()

        elif choice == "4":
            update_course_information()

        elif choice == "5":
            delete_course_record()

        elif choice == "0":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice. Please try again.")
