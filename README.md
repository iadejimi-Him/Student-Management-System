# Student Management System

A command-line Student Management System developed using Python and PostgreSQL.

## Project Overview

This project manages student records, department information, course information, and student course enrollments through a Python application connected to a PostgreSQL database.

It is also a practical learning project focused on Python programming, relational database management, SQL queries, database connectivity, and software development practices.

## Technologies Used

- Python 3
- PostgreSQL
- psycopg2
- python-dotenv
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
2. Register students for courses:
   - Academic year
   - Semester
   - Student ID
   - Course ID
3. Search for enrollments using enrollment ID.
4. Update enrollment information:
   - Academic year
   - Semester
   - Student ID
   - Course ID
5. Delete enrollment records:
   - Display enrollment details before deletion.
   - Require user confirmation.
6. Validate academic year format and semester selection.
7. Verify that students and courses exist before registration or updates.
8. Prevent duplicate enrollment of the same student in the same course, academic year, and semester.
9. Automatically generate enrollment IDs using PostgreSQL identity columns.
10. Handle database errors and maintain referential integrity.
### Academic Reports and Statistics

The system provides a reporting module for retrieving useful academic and administrative information from the PostgreSQL database.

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
7. Access all reports through the Reports submenu integrated into the main application (Option 9).

### General Features

- PostgreSQL database connectivity.
- Automatic ID generation using identity columns.
- Input validation and error handling.
- Parameterised SQL queries.
- Secure database credential management using environment variables.
- Modular application structure separating models and services.
- Main menu with dedicated department,course, and enrollment management submenus.
- Database transactions with commit and rollback handling.
- Referential integrity through PostgreSQL foreign key constraints.

## Project Structure

```text
├── models/
│   ├── student.py
│   ├── departments.py
│   ├── courses.py
│   ├── enrollments.py
│   ├── reports.py
│   └── results.py
│
├── services/
│   ├── student_service.py
│   ├── department_service.py
│   ├── course_service.py
│   ├── enrollment_service.py
│   ├── reports_service.py
│   └── results_service.py
```

## Setup Instructions

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add:

   ```env
   DB_PASSWORD=your_postgresql_password
   ```

5. Create the PostgreSQL database named `student_management_db`.
6. Run the application:

   ```bash
   python main.py
   ```

## Security

Database credentials are stored in a local `.env` file and excluded from version control through `.gitignore`.

Never upload your actual database password.

## Learning Objectives

- Python functions and modular programming.
- PostgreSQL database connectivity.
- SQL INSERT, SELECT, UPDATE and DELETE operations.
- Parameterised SQL queries.
- Database transactions and rollbacks.
- Primary keys, unique constraints and foreign keys.
- Database identity columns and automatic ID generation.
- Referential integrity.
- SQL JOIN operations for retrieving related student and course information.
- Composite unique constraints for preventing duplicate enrollments.
- Foreign key relationships between students, courses, and enrollments.
- Validation of academic year and semester inputs.
- Handling duplicate records using PostgreSQL constraint exceptions.
- Input validation and error handling.
- Environment variable management.
- Git and GitHub version control.
- Academic result management and score processing.
- Validation of continuous assessment and examination scores.
- PostgreSQL generated columns for automatic total score calculation.
- SQL UPDATE and DELETE operations for academic results.
- Handling unique and foreign key constraint violations.
- Retrieving academic results using multiple SQL JOIN operations.
- Separation of database operations and business logic.
## Future Improvements

- Automated report export to PDF and Excel.
- Comprehensive system testing and final improvements.
- Graphical user interface (GUI) or web-based interface.
- Authentication and role-based access control.

## Author

Ibrahim Adejimi

GitHub: https://github.com/iadejimi-Him
