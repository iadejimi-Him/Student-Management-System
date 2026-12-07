# Student Management System – Learning Journal

## Project Information
- **Project:** Student Management System
- **Developer:** Ibrahim Adejimi
- **Technologies:** Python, PostgreSQL, psycopg2, Git, GitHub
- **Repository:** https://github.com/iadejimi-Him/Student-Management-System

---

## Milestone 1: Project Setup and GitHub Publication

**Date:** 23 November 2026

### Work Completed
- Developed the initial Python and PostgreSQL project structure.
- Configured PostgreSQL database connectivity using psycopg2.
- Moved database credentials into a root `.env` file.
- Configured `python-dotenv` to load environment variables.
- Created a `.gitignore` file to protect environment files and exclude unnecessary files.
- Implemented student registration and student record retrieval.
- Tested the application and confirmed successful database connectivity.
- Initialized Git and committed the project.
- Connected the local repository to GitHub.
- Resolved the Git history merge conflict.
- Successfully pushed the project to GitHub.

### Features Implemented
1. PostgreSQL database connection.
2. Student registration.
3. Automatic student ID generation.
4. View all registered students.

### Skills Practised
- Python functions and modules.
- PostgreSQL connectivity.
- SQL INSERT and SELECT statements.
- Database transactions.
- Environment variables and credential protection.
- Git add, commit, pull, push, and merge.
- GitHub repository management.

### Current Project Status
- Initial project published on GitHub.
- Local and remote repositories synchronized.
- Working tree clean.

---

## Milestone 2: Student Search Functionality

**Date:** 30 November 2026

### Work Completed
- Implemented a student search function in the model layer.
- Created a parameterised SQL SELECT query to retrieve student records using student numbers.
- Implemented the search service to collect user input and display student information.
- Integrated the search functionality into the main application menu (Option 3).
- Added input validation to prevent empty student number searches.
- Implemented handling for student records that do not exist.
- Tested successful searches using an existing student record.
- Tested unsuccessful searches using a non-existing student number.
- Confirmed that the search feature works with PostgreSQL.

### Features Implemented
1. PostgreSQL database connection.
2. Student registration.
3. Automatic student ID generation.
4. View all registered students.
5. Search for students using their student numbers.
6. Empty-input validation.
7. Handling of unsuccessful search requests.

### Skills Practised
- Python functions and modular programming.
- SQL SELECT statements with WHERE conditions.
- Parameterised SQL queries.
- PostgreSQL database retrieval.
- Python variable assignment and function calls.
- Input validation and error handling.
- Testing and debugging Python applications.

### Testing Results
- Existing student search: Passed.
- Empty student number validation: Passed.
- Non-existing student search: Passed.

### Current Project Status
- Student registration working.
- View all students working.
- Search for student working.
- Project documentation updated locally.
- Milestone 2 successfully published on GitHub.

---

## Milestone 3: Student Information Update Functionality

**Date:** 2 December 2026

### Work Completed
- Implemented a student update function in the model layer.
- Used a whitelist of permitted database fields to control which student information can be updated.
- Created a service function that allows users to select the information they want to change.
- Integrated the update functionality into the main application menu (Option 4).
- Added validation for empty inputs, department IDs, gender, and date of birth.
- Implemented handling for students who do not exist.
- Used parameterised SQL queries to update student records.
- Tested successful updates to student names and email addresses.
- Restored the original test data after testing.
- Tested invalid menu choices and invalid input values.
- Confirmed that updated records are retrieved correctly from PostgreSQL.

### Features Implemented
1. Update student first name.
2. Update student last name.
3. Update student email.
4. Update student department ID.
5. Update student gender.
6. Update student date of birth.
7. Input validation and error handling.

### Skills Practised
- Python functions and modular programming.
- SQL UPDATE statements.
- Parameterised SQL queries.
- Database transactions and rollback.
- Input validation using Python.
- Date validation using datetime.
- Testing and debugging.
- Separating application logic into model and service layers.

### Testing Results
- Successful first-name update: Passed.
- Successful email update: Passed.
- Restoring original email: Passed.
- Non-existing student handling: Passed.
- Invalid menu choice: Passed.
- Invalid gender validation: Passed.
- Non-numeric department ID validation: Passed.
- Invalid date validation: Passed.
- Python syntax checks: Passed for all three application files.

### Current Project Status
- Student registration working.
- View all students working.
- Student search working.
- Student information update working.
- Milestone 3 successfully published on GitHub.

---

## Milestone 4: Student Deletion Functionality

**Date:** 7 December 2026

### Work Completed
- Implemented a student deletion function in the model layer.
- Created a service function to handle student deletion requests.
- Integrated the deletion functionality into the main application menu (Option 5).
- Implemented student number validation to prevent empty deletion requests.
- Added a student existence check before attempting deletion.
- Displayed student information before deletion to help users verify the selected record.
- Implemented a confirmation prompt requiring the user to enter Y before deletion.
- Added transaction handling using database commit and rollback.
- Implemented error handling for deletion failures.
- Tested successful deletion using a temporary student record.
- Verified that the deleted student no longer exists in PostgreSQL.
- Tested deletion cancellation to ensure existing student records remain intact.
- Tested PostgreSQL foreign-key protection using a student with existing enrollments.
- Confirmed that PostgreSQL prevents deletion of students referenced by enrollment records.

### Features Implemented
1. Delete student records using student numbers.
2. Display student details before deletion.
3. Require user confirmation before deletion.
4. Handle unsuccessful deletion requests.
5. Protect student records referenced by enrollment records.
6. Preserve database referential integrity through PostgreSQL foreign-key constraints.

### Skills Practised
- SQL DELETE statements.
- Python functions and modular programming.
- Parameterised SQL queries.
- Database transactions using COMMIT and ROLLBACK.
- PostgreSQL foreign-key constraints.
- Referential integrity.
- Exception handling in Python.
- Testing and debugging database operations.
- Integrating model and service functions into a command-line application.

### Testing Results
- Python syntax checks for main.py, student_service.py, and student.py: Passed.
- Main menu integration: Passed.
- Successful student lookup before deletion: Passed.
- Deletion cancellation using N: Passed.
- Successful deletion using Y: Passed.
- Database verification after deletion: Passed.
- Foreign-key constraint protection: Passed.
- Verification that an enrolled student's record and two enrollment records remained intact after a failed deletion: Passed.

### Current Project Status
- Student registration working.
- View all students working.
- Student search working.
- Student information update working.
- Student deletion working.
- Database referential integrity protection tested.
- Milestone 4 documentation updated locally.
- Milestone 4 successfully published on GitHub.
