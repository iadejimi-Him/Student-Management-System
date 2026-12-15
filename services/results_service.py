from models.results import (
    get_all_results,
    add_result,
    get_result_by_id,
    update_result,
    delete_result
)

def register_result():
    print("\n===== REGISTER STUDENT RESULT =====")

    try:
        enrollment_id = int(input("Enter Enrollment ID: "))

        if enrollment_id <= 0:
            print("Enrollment ID must be a positive number.")
            return

        ca_score = int(input("Enter CA Score (0-40): "))

        if ca_score < 0 or ca_score > 40:
            print("CA Score must be between 0 and 40.")
            return

        exam_score = int(input("Enter Exam Score (0-60): "))

        if exam_score < 0 or exam_score > 60:
            print("Exam Score must be between 0 and 60.")
            return

        result_id = add_result(
            enrollment_id,
            ca_score,
            exam_score
        )

        if result_id is not None:
            print("\n===== RESULT REGISTERED SUCCESSFULLY =====")
            print(f"Result ID: {result_id}")
            print(f"Enrollment ID: {enrollment_id}")
            print(f"CA Score: {ca_score}")
            print(f"Exam Score: {exam_score}")
            print(f"Total Score: {ca_score + exam_score}")

        else:
            print("\nResult registration failed.")

    except ValueError:
        print("Invalid input. Please enter numeric values.")

def view_all_results():
    print("\n===== ALL STUDENT RESULTS =====")

    results = get_all_results()

    if not results:
        print("No student results found.")
        return

    for result in results:
        print("\n" + "-" * 55)
        print(f"Result ID: {result[0]}")
        print(f"Enrollment ID: {result[1]}")
        print(f"Student Number: {result[2]}")
        print(f"Student Name: {result[3]} {result[4]}")
        print(f"Course Code: {result[5]}")
        print(f"Course Name: {result[6]}")
        print(f"Academic Year: {result[7]}")
        print(f"Semester: {result[8]}")
        print(f"CA Score: {result[9]}/40")
        print(f"Exam Score: {result[10]}/60")
        print(f"Total Score: {result[11]}/100")

    print("\n" + "-" * 55)
    print(f"Total Results: {len(results)}")

def search_result():
    print("\n===== SEARCH STUDENT RESULT =====")

    try:
        result_id = int(input("Enter Result ID: "))

        if result_id <= 0:
            print("Result ID must be a positive number.")
            return

        result = get_result_by_id(result_id)

        if result is not None:
            print("\n===== RESULT FOUND =====")
            print(f"Result ID: {result[0]}")
            print(f"Enrollment ID: {result[1]}")
            print(f"Student Number: {result[2]}")
            print(f"Student Name: {result[3]} {result[4]}")
            print(f"Course Code: {result[5]}")
            print(f"Course Name: {result[6]}")
            print(f"Academic Year: {result[7]}")
            print(f"Semester: {result[8]}")
            print(f"CA Score: {result[9]}/40")
            print(f"Exam Score: {result[10]}/60")
            print(f"Total Score: {result[11]}/100")

        else:
            print("No result found with that ID.")

    except ValueError:
        print("Invalid input. Please enter a numeric Result ID.")

def update_result_service():
    print("\n===== UPDATE STUDENT RESULT =====")

    try:
        result_id = int(input("Enter Result ID: "))

        if result_id <= 0:
            print("Result ID must be a positive number.")
            return

        existing_result = get_result_by_id(result_id)

        if existing_result is None:
            print("No result found with that ID.")
            return

        print("\n===== CURRENT RESULT =====")
        print(f"Student Name: {existing_result[3]} {existing_result[4]}")
        print(f"CA Score: {existing_result[9]}/40")
        print(f"Exam Score: {existing_result[10]}/60")
        print(f"Total Score: {existing_result[11]}/100")

        print("\nEnter the new scores:")

        ca_score = int(input("New CA Score (0-40): "))

        if ca_score < 0 or ca_score > 40:
            print("CA Score must be between 0 and 40.")
            return

        exam_score = int(input("New Exam Score (0-60): "))

        if exam_score < 0 or exam_score > 60:
            print("Exam Score must be between 0 and 60.")
            return

        success = update_result(
            result_id,
            ca_score,
            exam_score
        )

        if success:
            print("\nResult updated successfully.")
            print(f"New Total Score: {ca_score + exam_score}")
        else:
            print("\nResult update failed.")

    except ValueError:
        print("Invalid input. Please enter numeric values.")

def delete_result_service():
    print("\n===== DELETE STUDENT RESULT =====")

    try:
        result_id = int(input("Enter Result ID: "))

        if result_id <= 0:
            print("Result ID must be a positive number.")
            return

        existing_result = get_result_by_id(result_id)

        if existing_result is None:
            print("No result found with that ID.")
            return

        print("\n===== RESULT DETAILS =====")
        print(f"Student Name: {existing_result[3]} {existing_result[4]}")
        print(f"Course: {existing_result[5]} - {existing_result[6]}")
        print(f"Total Score: {existing_result[11]}/100")

        confirmation = input(
            "\nAre you sure you want to delete this result? (Y/N): "
        )

        if confirmation.strip().upper() == "Y":

            success = delete_result(result_id)

            if success:
                print("\nResult deleted successfully.")
            else:
                print("\nResult deletion failed.")

        else:
            print("\nResult deletion cancelled.")

    except ValueError:
        print("Invalid input. Please enter a numeric Result ID.")

def results_menu():
    while True:
        print("\n==============================")
        print("      RESULTS MANAGEMENT")
        print("==============================")
        print("1. Register Result")
        print("2. View All Results")
        print("3. Search Result")
        print("4. Update Result")
        print("5. Delete Result")
        print("0. Back to Main Menu")
        print("==============================")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_result()

        elif choice == "2":
            view_all_results()

        elif choice == "3":
            search_result()

        elif choice == "4":
            update_result_service()

        elif choice == "5":
            delete_result_service()

        elif choice == "0":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice. Please try again.")
