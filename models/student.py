from database.db_connection import get_connection

def register_student(
    student_number,
    first_name,
    last_name,
    email,
    department_id,
    gender,
    date_of_birth
):
    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO students(
                student_number,
                first_name,
                last_name,
                email,
                department_id,
                gender,
                date_of_birth
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            RETURNING student_id;
        """

        cursor.execute(
            query,
            (
                student_number,
                first_name,
                last_name,
                email,
                department_id,
                gender,
                date_of_birth
            )
        )

        student_id = cursor.fetchone()[0]
        connection.commit()

        return student_id

    except Exception:
        connection.rollback()
        print("Student registration failed. Please check the supplied information.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def get_all_students():
    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT *
            FROM public.students
            ORDER BY student_id;
        """

        cursor.execute(query)
        students = cursor.fetchall()

        return students

    except Exception:
        print("Unable to retrieve students. Please try again.")
        return []

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def search_student(student_number):
    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT *
            FROM public.students
            WHERE student_number = %s;
        """

        cursor.execute(query, (student_number,))
        student = cursor.fetchone()

        return student

    except Exception:
        print("Unable to search for student. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def update_student(student_number, field, new_value):
    # Only allow these student fields to be updated
    allowed_fields = {
        "first_name",
        "last_name",
        "email",
        "department_id",
        "gender",
        "date_of_birth"
    }

    if field not in allowed_fields:
        print("Invalid field selected.")
        return False

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = f"""
            UPDATE public.students
            SET {field} = %s
            WHERE student_number = %s;
        """

        cursor.execute(query, (new_value, student_number))

        if cursor.rowcount == 0:
            print("No student record was updated.")
            connection.rollback()
            return False

        connection.commit()
        print("Student information updated successfully!")

        return True

    except Exception:
        connection.rollback()
        print("Student update failed. Please check the supplied information.")
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def delete_student(student_number):
    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM public.students
            WHERE student_number = %s;
        """

        cursor.execute(query, (student_number,))

        if cursor.rowcount == 0:
            print("No student record was deleted.")
            connection.rollback()
            return False

        connection.commit()
        print("Student deleted successfully!")

        return True

    except Exception:
        connection.rollback()
        print("Student deletion failed. Please try again.")
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def get_student_by_id(student_id):
    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT *
            FROM public.students
            WHERE student_id = %s;
        """

        cursor.execute(query, (student_id,))
        student = cursor.fetchone()

        return student

    except Exception:
        print("Unable to retrieve student information. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
