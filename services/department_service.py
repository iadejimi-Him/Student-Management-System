from models.departments import (
    get_all_departments,
    add_department,
    get_department_by_id,
    update_department,
    delete_department
)

def view_all_departments():

    print("\n===== ALL DEPARTMENTS =====")

    departments = get_all_departments()

    if departments is None:
        print("Unable to retrieve departments.")
        return

    if not departments:
        print("No departments found.")
        return

    print("-" * 75)
    print(f"{'ID':<5} {'DEPARTMENT NAME':<50} {'CODE':<10}")
    print("-" * 75)

    for department in departments:

        department_id, department_name, department_code = department

        print(
            f"{department_id:<5} "
            f"{department_name:<50} "
            f"{department_code or 'N/A':<10}"
        )

    print("-" * 75)
    print(f"Total Departments: {len(departments)}")



def register_department():

    print("\n===== REGISTER NEW DEPARTMENT =====")

    department_name = input("Enter department name: ").strip()

    if not department_name:
        print("Department name cannot be empty.")
        return

    department_code = input("Enter department code (optional): ").strip()

    if not department_code:
        department_code = None

    department_id = add_department(
        department_name,
        department_code
    )

    if department_id is not None:
        print("\nDepartment registered successfully!")
        print(f"Department ID: {department_id}")
        print(f"Department Name: {department_name}")
        print(f"Department Code: {department_code or 'N/A'}")

    else:
        print("\nDepartment registration failed.")


def search_department():

    print("\n===== SEARCH DEPARTMENT =====")

    department_id = input("Enter department ID: ").strip()

    if not department_id:
        print("Department ID cannot be empty.")
        return

    if not department_id.isdigit():
        print("Invalid department ID. Please enter a number.")
        return

    department = get_department_by_id(int(department_id))

    if department is None:
        print("Department not found.")
        return

    department_id, department_name, department_code = department

    print("\nDepartment found successfully!")
    print("-" * 45)
    print(f"Department ID:   {department_id}")
    print(f"Department Name: {department_name}")
    print(f"Department Code: {department_code or 'N/A'}")
    print("-" * 45)

def update_department_information():

    print("\n===== UPDATE DEPARTMENT INFORMATION =====")

    department_id = input("Enter department ID: ").strip()

    if not department_id:
        print("Department ID cannot be empty.")
        return

    if not department_id.isdigit():
        print("Invalid department ID. Please enter a number.")
        return

    department_id = int(department_id)

    department = get_department_by_id(department_id)

    if department is None:
        print("Department not found.")
        return

    _, current_name, current_code = department

    print("\nCurrent Department Details")
    print(f"Department Name: {current_name}")
    print(f"Department Code: {current_code or 'N/A'}")

    print("\nEnter the new department details.")

    new_name = input(
        f"New department name [{current_name}]: "
    ).strip()

    if not new_name:
        new_name = current_name

    new_code = input(
        f"New department code [{current_code or 'N/A'}]: "
    ).strip()

    if not new_code:
        new_code = current_code

    confirmation = input(
        "\nDo you want to save these changes? (Y/N): "
    ).strip().upper()

    if confirmation != "Y":
        print("Department update cancelled.")
        return

    success = update_department(
        department_id,
        new_name,
        new_code
    )

    if success:
        print("\nDepartment updated successfully!")
    else:
        print("\nDepartment update failed.")

def delete_department_record():
    print("\n===== DELETE DEPARTMENT =====")

    department_id = input("Enter department ID: ").strip()

    if not department_id:
        print("Department ID cannot be empty.")
        return

    if not department_id.isdigit():
        print("Invalid department ID. Please enter a number.")
        return

    department_id = int(department_id)

    department = get_department_by_id(department_id)

    if department is None:
        print("Department not found.")
        return

    _, department_name, department_code = department

    print("\nDepartment Details")
    print(f"Department ID: {department_id}")
    print(f"Department Name: {department_name}")
    print(f"Department Code: {department_code or 'N/A'}")

    confirmation = input(
        "\nAre you sure you want to delete this department? (Y/N): "
    ).strip().upper()

    if confirmation != "Y":
        print("Department deletion cancelled.")
        return

    success = delete_department(department_id)

    if success:
        print("\nDepartment deleted successfully!")
    else:
        print("\nDepartment deletion failed.")
        print("The department may be linked to existing students or courses.")

def manage_departments():

    while True:

        print("\n================================")
        print("       DEPARTMENT MANAGEMENT")
        print("================================")

        print("1. View All Departments")
        print("2. Register New Department")
        print("3. Search Department")
        print("4. Update Department")
        print("5. Delete Department")
        print("0. Back to Main Menu")

        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_all_departments()

        elif choice == "2":
            register_department()

        elif choice == "3":
            search_department()

        elif choice == "4":
            update_department_information()

        elif choice == "5":
            delete_department_record()

        elif choice == "0":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice. Please try again.")

        input("\nPress Enter to continue...")