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


---

## Milestone 5: Department Management Functionality

**Date:** 7 December 2026

### Work Completed
- Inspected the existing PostgreSQL department table and its foreign-key relationships.
- Configured automatic department ID generation using a PostgreSQL identity column.
- Synchronized the department ID sequence with existing department records.
- Implemented department retrieval in the model layer.
- Implemented department registration with automatically generated IDs.
- Implemented department search using department ID.
- Implemented department information updates.
- Implemented department deletion with transaction handling and rollback.
- Created a department service layer to handle user interaction and input validation.
- Added a Department Management submenu to the main application.
- Integrated the submenu into the main menu (Option 6).
- Added validation for empty department names and invalid department IDs.
- Implemented optional department codes.
- Tested successful registration, searching, updating, and deletion.
- Restored original department data after testing.
- Tested PostgreSQL foreign-key protection by attempting to delete a department linked to existing student records.
- Confirmed that PostgreSQL rejected the deletion and preserved the department record.
- Updated the README to document department management functionality.

### Features Implemented
1. View all departments.
2. Register new departments.
3. Search departments using department ID.
4. Update department names and codes.
5. Delete departments with user confirmation.
6. Automatically generate department IDs.
7. Handle deletion failures caused by existing student or course references.
8. Department Management submenu integrated into the main application.
9. Preserve database referential integrity.

### Skills Practised
- Python functions and modular programming.
- PostgreSQL identity columns and sequence management.
- SQL INSERT, SELECT, UPDATE and DELETE statements.
- Parameterised SQL queries.
- Database transactions and rollback.
- PostgreSQL foreign-key constraints.
- Referential integrity.
- Input validation and exception handling.
- Separating model and service layers.
- Integrating application submenus.
- Testing and debugging database operations.

### Testing Results
- Python syntax checks for department model, department service, and main application: Passed.
- Department retrieval: Passed.
- Department registration: Passed.
- Automatic department ID generation: Passed.
- Department search: Passed.
- Department update: Passed.
- Department deletion: Passed.
- Main menu and department submenu integration: Passed.
- Return from department submenu to main menu: Passed.
- Foreign-key constraint protection: Passed.
- Verification that a department referenced by students remained intact after a failed deletion: Passed.
- Restoration of original department data: Passed.
- Final database verification confirming the original 10 departments: Passed.

### Current Project Status
- Student registration working.
- View all students working.
- Student search working.
- Student information update working.
- Student deletion working.
- Department management working.
- Department submenu integrated into the main application.
- Database referential integrity protection tested.
- README updated locally.
- Milestone 5 documentation updated and published to GitHub.
- GitHub publication: Published.
- Commit: 10268db (Add department management functionality).
---

## Milestone 6: Course Management Functionality

**Date:** 11 December 2026

### Work Completed
- Inspected the existing PostgreSQL courses table, its columns, constraints, and foreign-key relationships.
- Configured automatic course ID generation using a PostgreSQL identity column.
- Synchronized the course ID sequence with existing course records.
- Implemented course retrieval in the model layer, including a JOIN with the departments table to display department names.
- Implemented course registration with automatically generated IDs.
- Implemented course search using course ID.
- Implemented course information updates.
- Implemented course deletion with transaction handling and rollback.
- Created a course service layer to handle user interaction, input validation, and error handling.
- Added validation for course codes, course names, course units, and department IDs.
- Enforced course unit validation between 1 and 6.
- Added a Course Management submenu with options to view, register, search, update, and delete courses.
- Integrated Course Management into the main application menu (Option 7).
- Implemented confirmation prompts before course updates and deletions.
- Tested successful course registration, searching, updating, and deletion.
- Tested duplicate course code protection through PostgreSQL unique constraints.
- Tested invalid department references through PostgreSQL foreign-key constraints.
- Tested deletion cancellation and confirmed that existing course records remain intact.
- Tested PostgreSQL foreign-key protection by attempting to delete a course referenced by enrollment records.
- Confirmed that PostgreSQL rejected the deletion and preserved the course record.
- Removed temporary test records and verified that the original 30 courses remained.
- Updated the README to document course management functionality.

### Features Implemented
1. View all courses with their associated department names.
2. Register new courses.
3. Search courses using course ID.
4. Update course codes, names, units, and department assignments.
5. Delete courses with user confirmation.
6. Automatically generate course IDs using PostgreSQL identity columns.
7. Validate course codes, course names, course units, and department IDs.
8. Prevent duplicate course codes.
9. Protect courses referenced by existing enrollment records.
10. Course Management submenu integrated into the main application.

### Skills Practised
- Python functions and modular programming.
- PostgreSQL identity columns and sequence management.
- SQL INSERT, SELECT, UPDATE and DELETE statements.
- SQL JOIN operations.
- Parameterised SQL queries.
- Database transactions using COMMIT and ROLLBACK.
- PostgreSQL primary-key, unique, CHECK, and foreign-key constraints.
- Referential integrity.
- Input validation and exception handling.
- Separating model and service layers.
- Integrating application submenus.
- Testing and debugging database operations.

### Testing Results
- Python syntax checks for course model, course service, and main application: Passed.
- Full project compilation using compileall: Passed.
- Course retrieval with department names: Passed.
- Course registration: Passed.
- Automatic course ID generation: Passed.
- Duplicate course code rejection: Passed.
- Invalid department reference rejection: Passed.
- Course search: Passed.
- Course update: Passed.
- Course update cancellation: Passed.
- Course deletion: Passed.
- Course deletion cancellation: Passed.
- Non-numeric course ID validation: Passed.
- Non-existing course handling: Passed.
- Foreign-key constraint protection for enrolled courses: Passed.
- Verification that a course referenced by enrollments remained intact after a failed deletion: Passed.
- Main menu and Course Management submenu integration: Passed.
- Return from Course Management submenu to main menu: Passed.
- Final database verification confirming the original 30 courses and no remaining temporary test courses: Passed.

### Current Project Status
- Student management working.
- Department management working.
- Course management working.
- Student, Department, and Course Management submenus integrated into the application.
- Database referential integrity protection tested.
- README updated and published to GitHub.
- Milestone 6 implementation and testing completed.
- GitHub publication: Published.
- Commit: 44ba697 (Add course management functionality).
---

## Milestone 7: Student Enrollment Management Functionality

**Date:** 14 December 2026

### Work Completed
- Inspected the existing PostgreSQL enrollments table, its columns, constraints, and foreign-key relationships.
- Implemented enrollment retrieval in the model layer using SQL JOIN operations to retrieve related student and course information.
- Implemented student enrollment registration with automatically generated enrollment IDs.
- Implemented enrollment search using enrollment ID.
- Implemented enrollment information updates.
- Implemented enrollment deletion with transaction handling and rollback.
- Created an enrollment service layer to handle user interaction, input validation, and error handling.
- Added validation for academic year format and semester selection.
- Implemented student and course existence checks before registration and updates.
- Added duplicate enrollment protection using PostgreSQL unique constraints.
- Added friendly error handling for duplicate enrollment attempts.
- Added an Enrollment Management submenu with options to view, register, search, update, and delete enrollments.
- Integrated Enrollment Management into the main application menu (Option 8).
- Implemented confirmation prompts before enrollment updates and deletions.
- Tested successful enrollment registration, searching, updating, and deletion.
- Tested update and deletion cancellation to ensure existing records remain unchanged.
- Tested invalid menu selection and submenu navigation.
- Removed temporary test enrollment records and verified that the five original enrollment records remained intact.
- Updated the README to document enrollment management functionality.

### Features Implemented
1. View all student enrollments with student and course details.
2. Register students for courses.
3. Search enrollments using enrollment ID.
4. Update academic year, semester, student ID, and course ID.
5. Delete enrollment records with user confirmation.
6. Automatically generate enrollment IDs using PostgreSQL identity columns.
7. Validate academic year and semester inputs.
8. Verify student and course records before registration and updates.
9. Prevent duplicate student-course enrollments for the same academic year and semester.
10. Enrollment Management submenu integrated into the main application.

### Skills Practised
- Python functions and modular programming.
- SQL INSERT, SELECT, UPDATE and DELETE statements.
- SQL JOIN operations.
- Parameterised SQL queries.
- PostgreSQL identity columns.
- Composite unique constraints.
- Primary-key and foreign-key constraints.
- Database transactions using COMMIT and ROLLBACK.
- Exception handling using psycopg2.
- Input validation and error handling.
- Referential integrity.
- Separating model and service layers.
- Integrating application submenus.
- Testing and debugging database operations.

### Testing Results
- Python syntax checks: Passed.
- Full project compilation using compileall: Passed.
- Enrollment retrieval with student and course details: Passed.
- Enrollment registration: Passed.
- Automatic enrollment ID generation: Passed.
- Duplicate enrollment rejection: Passed.
- Academic year and semester validation: Tested.
- Student and course existence checks: Tested.
- Enrollment search: Passed.
- Enrollment update: Passed.
- Enrollment update cancellation: Passed.
- Enrollment deletion: Passed.
- Enrollment deletion cancellation: Passed.
- Duplicate enrollment update protection: Passed.
- Invalid submenu choice handling: Passed.
- Main menu and Enrollment Management submenu integration: Passed.
- Return from Enrollment Management submenu to main menu: Passed.
- Final database verification confirming the five original enrollment records remained intact: Passed.

### Current Project Status
- Student management working.
- Department management working.
- Course management working.
- Enrollment management working.
- Student, Department, Course, and Enrollment Management submenus integrated into the application.
- Database referential integrity protection implemented and tested.
- README updated locally.
- Milestone 7 implementation and testing completed.
- GitHub publication: Published.
---

## Milestone 8: Academic Reports and Statistics

**Date:** 14 December 2026

### Work Completed
- Inspected the existing PostgreSQL tables and relationships required for academic reporting.
- Created `models/reports.py` to implement database queries for academic and administrative reports.
- Implemented general system statistics using SQL COUNT operations.
- Implemented student distribution reports grouped by department.
- Implemented course distribution reports grouped by department.
- Implemented enrollment statistics grouped by academic year and semester.
- Implemented an academic performance report by joining results, enrollments, students, courses, and departments.
- Created `services/reports_service.py` to handle report presentation and user interaction.
- Implemented a Reports submenu with five reporting options.
- Integrated the Reports submenu into the main application menu (Option 9).
- Tested all five reports using existing PostgreSQL records.
- Verified that the Reports submenu returns correctly to the main menu.

### Features Implemented
1. General system statistics.
2. Students per department report.
3. Courses per department report.
4. Enrollment statistics by academic year and semester.
5. Academic performance report displaying CA, examination, and total scores.
6. Reports submenu integrated into the main application.
7. Database retrieval and error handling through the model layer.

### Skills Practised
- Python functions and modular programming.
- SQL aggregate functions, including COUNT.
- SQL GROUP BY and ORDER BY clauses.
- SQL LEFT JOIN and INNER JOIN operations.
- Retrieving related records from multiple PostgreSQL tables.
- Academic data reporting.
- Separating database queries from presentation logic.
- Integrating application submenus.
- Testing and debugging database queries.

### Testing Results
- General statistics report: Passed.
- Students per department report: Passed.
- Courses per department report: Passed.
- Enrollment statistics report: Passed.
- Academic performance report: Passed.
- Reports submenu navigation: Passed.
- Return from Reports submenu to main menu: Passed.
- Python syntax check for `reports_service.py`: Passed.
- Main application syntax check: Passed.
- Full project compilation using `compileall`: Passed.

### Verified Database Statistics
- Total students: 16.
- Total departments: 10.
- Total courses: 30.
- Total enrollments: 5.
- Total academic performance records retrieved: 5.

### Current Project Status
- Student management working.
- Department management working.
- Course management working.
- Enrollment management working.
- Academic reports and statistics working.
- All management and reporting submenus integrated into the main application.
- Database relationships and referential integrity maintained.
- README updated locally.
- Milestone 8 implementation and testing completed.
- GitHub publication: Published.
---

## Milestone 9: Results Management

**Date:** 15 December 2026

### Work Completed
- Inspected the PostgreSQL results table and its constraints.
- Created `models/results.py` to implement database operations for academic results.
- Implemented result registration using enrollment IDs.
- Implemented retrieval of all academic results.
- Implemented result searching using result IDs.
- Implemented result score updates.
- Implemented result deletion.
- Created `services/results_service.py` to handle business logic, input validation, and result presentation.
- Implemented a Results Management submenu with five operations.
- Integrated Results Management into the main application menu (Option 10).
- Implemented CA score validation (0–40).
- Implemented examination score validation (0–60).
- Used PostgreSQL generated columns to calculate total scores automatically.
- Implemented error handling for invalid enrollment references and duplicate result registrations.

### Features Implemented
1. Register student results.
2. View all registered results.
3. Search for results using Result ID.
4. Update continuous assessment and examination scores.
5. Delete results with confirmation.
6. Automatic total score calculation out of 100.
7. Results Management submenu integrated into the main application.

### Skills Practised
- Python functions and modular programming.
- SQL INSERT, SELECT, UPDATE and DELETE operations.
- SQL JOIN operations across related database tables.
- PostgreSQL generated columns.
- Database constraints and referential integrity.
- Score validation and input handling.
- Exception handling for database operations.
- Database transaction management using commit and rollback.
- Separation of database operations from business logic.
- Integration and testing of application submenus.

### Testing Results
- Results model syntax check: Passed.
- Results service syntax check: Passed.
- Main application syntax check: Passed.
- Result registration: Passed.
- View all results: Passed.
- Search result: Passed.
- Update result: Passed.
- Delete result: Passed.
- Automatic total score recalculation: Passed.
- Invalid enrollment ID rejection through foreign key constraint: Passed.
- Main menu and Results Management submenu integration: Passed.
- Results submenu navigation: Tested.

### Current Project Status
- Student management working.
- Department management working.
- Course management working.
- Enrollment management working.
- Academic reports and statistics working.
- Results management working.
- All management and reporting submenus integrated into the main application.
- PostgreSQL relationships and referential integrity maintained.
- README updated locally.
- Milestone 9 implementation and functional testing completed.
- GitHub publication: Published.
---

## Milestone 10: Authentication and Role-Based Access Control

**Date:** 21 December 2026

### Work Completed
- Created the PostgreSQL `users` table for application user accounts.
- Implemented password hashing and verification using Python's built-in scrypt algorithm.
- Created `utils/security.py` for password security operations.
- Created `models/users.py` for database operations involving user accounts.
- Created `services/auth_service.py` for authentication and user account management.
- Implemented secure user login and logout workflows.
- Implemented Administrator and Staff user roles.
- Created `utils/permissions.py` to manage role-based permissions.
- Integrated permission checks into the main application menu and operations.
- Implemented Administrator-controlled Staff account registration.
- Implemented user account activation and deactivation.
- Prevented deactivation of the last active Administrator account.
- Implemented protection against users deactivating their own accounts.
- Created `setup_admin.py` for one-time initial Administrator account creation.
- Integrated authentication into the main application.

### Features Implemented
1. Secure login and logout.
2. Password hashing and verification using scrypt.
3. Administrator and Staff roles.
4. Role-based access control.
5. Administrator-controlled Staff registration.
6. User account activation and deactivation.
7. Protection of the last active Administrator account.
8. Permission-controlled application menus.
9. Initial Administrator account setup.

### Skills Practised
- Password hashing and verification.
- Authentication and authorization.
- Role-based access control (RBAC).
- Python security utilities.
- PostgreSQL user account management.
- Secure login and logout workflows.
- Session management.
- Permission checking and access restrictions.
- Database transactions and exception handling.
- Integration of authentication into an existing application.

### Testing Results
- Password hash generation: Passed.
- Correct password verification: Passed.
- Incorrect password verification: Passed.
- Malformed password hash handling: Passed.
- Administrator login: Passed.
- Staff login: Passed.
- Incorrect login credentials: Passed.
- Staff account registration: Passed.
- Duplicate username rejection: Passed.
- Role permission checks: Passed.
- Administrator-only menu restrictions: Passed.
- User account activation and deactivation: Passed.
- Last active Administrator protection: Passed.
- Python syntax checks: Passed.
- Main application authentication integration: Passed.

### Current Project Status
- Student management working.
- Department management working.
- Course management working.
- Enrollment management working.
- Academic reports and statistics working.
- Results management working.
- User authentication and role-based access control implemented.
- Administrator and Staff account management implemented.
- Initial Administrator setup implemented.
- README updated locally.
- Milestone 10 implementation and functional testing completed.
- GitHub publication: Published.
Commit:08ce7e4(add user authentication and role-based access control).

## Milestone 11: Automated Testing

**Date:** 29 December 2026

### Work Completed
- Established an automated testing structure using Python's built-in `unittest` framework.
- Created test modules for authentication, course management, department management, enrollment management, permissions, reports, results, security, and student management.
- Implemented unit tests for application service functions.
- Used mock objects to isolate application logic from PostgreSQL database operations.
- Tested successful operations, invalid inputs, unsuccessful requests, and database-related error handling.
- Tested authentication workflows and role-based permissions.
- Tested password hashing and verification.
- Identified and corrected issues discovered during testing.
- Improved test organization and naming consistency.
- Executed the complete automated test suite.

### Features and Testing Coverage
1. Automated testing of student services.
2. Automated testing of department services.
3. Automated testing of course services.
4. Automated testing of enrollment services.
5. Automated testing of reports services.
6. Automated testing of results services.
7. Automated testing of authentication services.
8. Automated testing of role-based permissions.
9. Automated testing of password security functions.
10. Mocking database operations to test application logic independently.

### Skills Practised
- Python's `unittest` framework.
- Unit testing and test case organization.
- Mocking and patching with `unittest.mock`.
- Testing application service layers.
- Testing authentication and authorization.
- Testing security functions.
- Identifying and debugging software defects.
- Regression testing.
- Running automated test suites from the command line.

### Testing Results
- Student service tests: Passed.
- Department service tests: Passed.
- Course service tests: Passed.
- Enrollment service tests: Passed.
- Reports service tests: Passed.
- Results service tests: Passed.
- Authentication service tests: Passed.
- Permission tests: Passed.
- Security tests: Passed.
- Full automated test suite: 138 tests passed.

### Current Project Status
- Automated test suite established.
- Core application services covered by unit tests.
- Authentication and permission checks tested.
- Security utilities tested.
- Regression testing integrated into the development workflow.
- Milestone 11 implementation and testing completed.
- GitHub publication: Published.
- Commit: `c183395` (Add automated unit tests for application services).

---

## Milestone 12: Application Validation and Error Handling

**Date:** 30 December 2026

### Work Completed
- Reviewed application model and service functions for validation and error-handling consistency.
- Improved database error handling across student, department, course, enrollment, results, and reports operations.
- Reviewed database connection handling and transaction management.
- Improved handling of database exceptions to ensure failed operations do not leave incomplete transactions.
- Reviewed input validation across application services.
- Updated automated tests to cover the improved validation and database error-handling behaviour.
- Executed the complete automated test suite after the changes.
- Checked the application for Python compilation errors.
- Verified Git whitespace and patch consistency.
- Committed and pushed the completed changes to GitHub.

### Improvements Completed
1. Improved input validation across application operations.
2. Improved database exception handling.
3. Improved transaction rollback handling for failed database operations.
4. Improved consistency in handling unsuccessful database operations.
5. Expanded automated test coverage for validation and error-handling scenarios.
6. Verified application compilation and test execution.

### Skills Practised
- Python exception handling.
- PostgreSQL transaction management.
- Database connection management.
- Input validation.
- Unit testing and regression testing.
- Debugging database-related application errors.
- Code review and maintenance.
- Git diff inspection and commit management.
- Publishing project improvements to GitHub.

### Testing Results
- Full automated test suite: 143 tests passed.
- Python project compilation using `python -m compileall -q .`: Passed.
- Git whitespace validation using `git diff --check`: Passed.
- Database error-handling tests: Passed.
- Application validation tests: Passed.
- No test failures reported.

### Current Project Status
- Student management implemented.
- Department management implemented.
- Course management implemented.
- Enrollment management implemented.
- Academic reports and statistics implemented.
- Results management implemented.
- Authentication and role-based access control implemented.
- Automated unit testing implemented.
- Application validation and database error handling improved.
- Administrator and Staff access restrictions manually verified.
- Administrator login and application navigation manually tested.
- Staff login, restricted menu access, and logout manually tested.
- Application exit manually tested.
- All 143 automated tests passing.
- Milestone 12 implementation and testing completed.
- GitHub publication: Published.
- Commit: `5e06d32` (Improve application validation and database error handling).