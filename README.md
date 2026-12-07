# Student Management System

A command-line Student Management System developed using Python and PostgreSQL.

## Project Overview

This project manages student records and department information through a Python application connected to a PostgreSQL database.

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

### General Features

- PostgreSQL database connectivity.
- Automatic student ID generation.
- Input validation and error handling.
- Parameterised SQL queries.
- Secure database credential management using environment variables.
- Modular application structure.
- Main menu and department management submenu.

## Project Structure

```text
Student_Management_System/
│
├── database/
│   └── db_connection.py
│
├── models/
│   ├── student.py
│   └── departments.py
│
├── services/
│   ├── student_service.py
│   └── department_service.py
│
├── utils/
│
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
└── LEARNING_JOURNAL.md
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
- Foreign key constraints and referential integrity.
- Input validation and error handling.
- Environment variable management.
- Git and GitHub version control.

## Future Improvements

- Course management.
- Student enrollment management.
- Student reports.
- Final testing and project improvements.

## Author

Ibrahim Adejimi

GitHub: https://github.com/iadejimi-Him
