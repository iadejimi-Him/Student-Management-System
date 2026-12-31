# Student Management System

A command-line Student Management System developed using Python and PostgreSQL.

## Project Overview

This project manages student records, department information, course information, student course enrollments, academic results, and user accounts through a Python application connected to a PostgreSQL database.

It is also a practical learning project focused on Python programming, relational database management, SQL queries, database connectivity, application security, automated testing, and software development practices.

## Technologies Used

- Python 3
- PostgreSQL
- psycopg2
- python-dotenv
- unittest
- Git and GitHub
- Visual Studio Code

## Current Features

### Student Management

1. Register new students.
2. View all registered students.
3. Search for students using their student number.
4. Update student information:
   - First name
   - Last name
   - Email
   - Department ID
   - Gender
   - Date of birth
5. Delete student records:
   - Search for students before deletion.
   - Display student details for confirmation.
   - Require user confirmation before deletion.
   - Handle deletion errors caused by existing enrollment records.
   - Preserve database referential integrity.

### Department Management

1. View all departments.
2. Register new departments.
3. Search departments using department ID.
4. Update department information:
   - Department name
   - Department code
5. Delete departments:
   - Display department details before deletion.
   - Require user confirmation.
   - Prevent deletion of departments linked to existing students or courses.
6. Automatically generate department IDs using PostgreSQL identity columns.
7. Validate user input and handle database errors.

### Course Management

1. View all courses, including their associated department names.
2. Register new courses:
   - Course code
   - Course name
   - Course unit
   - Department ID
3. Search for courses using course ID.
4. Update course information:
   - Course code
   - Course name
   - Course unit
   - Department ID
5. Delete courses:
   - Display course details before deletion.
   - Require user confirmation.
   - Prevent deletion of courses linked to existing enrollment records.
6. Automatically generate course IDs using PostgreSQL identity columns.
7. Validate course codes, course names, course units, and department IDs.
8. Enforce database constraints, including unique course codes and valid department references.
9. Restrict course units to values between 1 and 6.

### Enrollment Management

1. View all student enrollments, including student and course details.
2. Register students for courses using:
   - Academic year
   - Semester
   - Student ID
   - Course ID
3. Search for enrollments using enrollment ID.
4. Update enrollment information.
5. Delete enrollment records with user confirmation.
6. Validate academic year format and semester selection.
7. Verify that students and courses exist before registration or updates.
8. Prevent duplicate enrollment of the same student in the same course, academic year, and semester.
9. Automatically generate enrollment IDs using PostgreSQL identity columns.
10. Handle database errors and maintain referential integrity.

### Academic Reports and Statistics

The system provides a reporting module for retrieving useful academic and administrative information.

1. Generate general system statistics:
   - Total number of students.
   - Total number of departments.
   - Total number of courses.
   - Total number of enrollments.
2. View the number of students in each department.
3. View the number of courses in each department.
4. View enrollment statistics grouped by academic year and semester.
5. Generate academic performance reports showing:
   - Student number and name.
   - Department.
   - Course code and course name.
   - Academic year and semester.
   - Continuous Assessment (CA) score.
   - Examination score.
   - Total score.
6. Use SQL aggregate functions, GROUP BY, LEFT JOIN, and INNER JOIN to generate reports.

### Results Management

1. Register student academic results using enrollment IDs.
2. View all registered academic results.
3. Search for results using Result ID.
4. Update Continuous Assessment and examination scores.
5. Delete results with user confirmation.
6. Validate CA scores between 0 and 40.
7. Validate examination scores between 0 and 60.
8. Automatically calculate total scores out of 100 using PostgreSQL generated columns.

### User Authentication and Role-Based Access Control

The application includes an authentication system that controls access based on user roles.

1. Secure user login and logout.
2. Password hashing using Python's built-in scrypt algorithm.
3. Two user roles:
   - Administrator
   - Staff
4. Role-based permissions for application operations.
5. Administrator-controlled Staff account registration.
6. User account management, including activation and deactivation.
7. Protection against deactivating the last active Administrator.
8. One-time initial Administrator account setup.
9. Restricted menu options based on the authenticated user's permissions.

### General Features

- PostgreSQL database connectivity.
- Automatic ID generation using identity columns.
- Input validation and error handling.
- Parameterised SQL queries.
- Secure database credential management using environment variables.
- Password hashing and verification using scrypt.
- User authentication and session management.
- Role-based access control for Administrator and Staff users.
- Administrator-controlled user account management.
- Modular application structure separating models, services, database operations, and utilities.
- Permission-controlled application menus.
- Database transactions with commit and rollback handling.
- Referential integrity through PostgreSQL foreign key constraints.

## Automated Testing

The project includes an automated test suite built with Python's `unittest` framework.

The tests cover:

- Authentication services.
- Course management services.
- Department management services.
- Enrollment management services.
- Permission checking.
- Reporting services.
- Results management services.
- Security and password handling.
- Student management services.

**Latest verified test result:** 143 tests passed.

Run the test suite from the project root:

```bash
python -m unittest discover -s tests -v
```

## Project Structure

```text
Student_Management_System/
|
|-- database/
|   |-- db_connection.py
|
|-- models/
|   |-- student.py
|   |-- departments.py
|   |-- courses.py
|   |-- enrollments.py
|   |-- reports.py
|   |-- results.py
|   |-- users.py
|
|-- services/
|   |-- student_service.py
|   |-- department_service.py
|   |-- course_service.py
|   |-- enrollment_service.py
|   |-- reports_service.py
|   |-- results_service.py
|   |-- auth_service.py
|
|-- utils/
|   |-- security.py
|   |-- permissions.py
|
|-- tests/
|   |-- __init__.py
|   |-- test_auth_service.py
|   |-- test_course_service.py
|   |-- test_department_service.py
|   |-- test_enrollment_service.py
|   |-- test_permissions.py
|   |-- test_reports_service.py
|   |-- test_results_service.py
|   |-- test_security.py
|   |-- test_student_service.py
|
|-- setup_admin.py
|-- main.py
|-- requirements.txt
|-- README.md
|-- LEARNING_JOURNAL.md
|-- .gitignore
```

## Setup Instructions

### Prerequisites

- Python 3 installed.
- PostgreSQL installed and running.
- Git installed.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/iadejimi-Him/Student-Management-System.git
   ```

2. Navigate into the project directory:

   ```bash
   cd Student-Management-System
   ```

3. Create a Python virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment.

   On Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Create a `.env` file in the project root:

   ```env
   DB_PASSWORD=your_postgresql_password
   ```

7. Create the PostgreSQL database named `student_management_db`.

8. Ensure the required application tables and database constraints have been created in PostgreSQL. Database schema initialization is currently a manual prerequisite; the repository does not include an automatic schema setup script.

9. Create the initial Administrator account:

   ```bash
   python setup_admin.py
   ```

10. Start the application:

    ```bash
    python main.py
    ```

11. Log in using your Administrator credentials.

**Note:** Initial Administrator setup is only permitted when no Administrator account exists.

## Security

- Database credentials are stored in a local `.env` file and excluded from version control through `.gitignore`.
- Passwords are hashed using Python's scrypt algorithm.
- Plain-text passwords are not stored in the database.
- User access is controlled through Administrator and Staff roles.
- Administrative operations are restricted using role-based permissions.
- SQL queries use parameterised statements to help prevent SQL injection.

Never upload your actual database password or expose user credentials.

## Learning Objectives

- Python functions and modular programming.
- PostgreSQL database connectivity.
- SQL INSERT, SELECT, UPDATE and DELETE operations.
- Parameterised SQL queries.
- Database transactions and rollbacks.
- Primary keys, unique constraints and foreign keys.
- Database identity columns and automatic ID generation.
- Referential integrity.
- SQL JOIN operations for retrieving related records.
- Composite unique constraints for preventing duplicate enrollments.
- Validation of academic year and semester inputs.
- Handling duplicate records using PostgreSQL constraint exceptions.
- Input validation and error handling.
- Environment variable management.
- Git and GitHub version control.
- Academic result management and score processing.
- Validation of continuous assessment and examination scores.
- PostgreSQL generated columns for automatic total score calculation.
- Separation of database operations and business logic.
- Password hashing and verification using Python's scrypt algorithm.
- Authentication and authorization.
- Role-based access control.
- Managing user accounts with PostgreSQL.
- Implementing secure login and logout workflows.
- Session management and permission checking.
- Account activation and deactivation.
- Automated testing with Python's unittest framework.

## Future Improvements

- Automated report export to PDF and Excel.
- Login attempt limiting and additional security hardening.
- Graphical user interface (GUI) or web-based interface.
- Database schema initialization script.
- Deployment and production database configuration.

## Author

Ibrahim Adejimi

GitHub: https://github.com/iadejimi-Him
