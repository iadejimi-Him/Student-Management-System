from database.db_connection import get_connection
from psycopg2 import errors
def get_all_enrollments():
    connection = get_connection()
    if connection is None:
        return None
    cursor = None
    try:
        cursor = connection.cursor()
        query = """
            SELECT
                e.enrollment_id,
                e.academic_year,
                e.semester,
                e.student_id,
                s.student_number,
                s.first_name,
                s.last_name,
                e.course_id,
                c.course_code,
                c.course_name
            FROM public.enrollments e
            JOIN public.students s
                ON e.student_id = s.student_id
            JOIN public.courses c
                ON e.course_id = c.course_id
            ORDER BY e.enrollment_id;
        """
        cursor.execute(query)
        enrollments = cursor.fetchall()
        return enrollments
    except Exception as error:
        print("Error retrieving enrollments:", error)
        return None
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()
def add_enrollment(academic_year, semester, student_id, course_id):
    connection = get_connection()
    if connection is None:
        return None
    cursor = None
    try:
        cursor = connection.cursor()
        query = """
            INSERT INTO public.enrollments (
                academic_year,
                semester,
                student_id,
                course_id
            )
            VALUES (%s, %s, %s, %s)
            RETURNING enrollment_id;
        """
        cursor.execute(
            query,
            (academic_year, semester, student_id, course_id)
        )
        enrollment_id = cursor.fetchone()[0]
        connection.commit()
        return enrollment_id
    except errors.UniqueViolation:
        connection.rollback()
        print(
            "This student is already enrolled in this course "
            "for the selected academic year and semester."
        )
        return None
    except Exception as error:
        connection.rollback()
        print("Error registering enrollment:", error)
        return None
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()
def get_enrollment_by_id(enrollment_id):
    connection = get_connection()
    if connection is None:
        return None
    cursor = None
    try:
        cursor = connection.cursor()
        query = """
            SELECT
                e.enrollment_id,
                e.academic_year,
                e.semester,
                e.student_id,
                s.student_number,
                s.first_name,
                s.last_name,
                e.course_id,
                c.course_code,
                c.course_name
            FROM public.enrollments e
            JOIN public.students s
                ON e.student_id = s.student_id
            JOIN public.courses c
                ON e.course_id = c.course_id
            WHERE e.enrollment_id = %s;
        """
        cursor.execute(query, (enrollment_id,))
        enrollment = cursor.fetchone()
        return enrollment
    except Exception as error:
        print("Error searching for enrollment:", error)
        return None
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()
def update_enrollment(
    enrollment_id,
    academic_year,
    semester,
    student_id,
    course_id
):
    connection = get_connection()
    if connection is None:
        return False
    cursor = None
    try:
        cursor = connection.cursor()
        query = """
            UPDATE public.enrollments
            SET
                academic_year = %s,
                semester = %s,
                student_id = %s,
                course_id = %s
            WHERE enrollment_id = %s;
        """
        cursor.execute(
            query,
            (
                academic_year,
                semester,
                student_id,
                course_id,
                enrollment_id
            )
        )
        if cursor.rowcount == 0:
            connection.rollback()
            return False
        connection.commit()
        return True
    except Exception as error:
        connection.rollback()
        print("Error updating enrollment:", error)
        return False
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()
def delete_enrollment(enrollment_id):
    connection = get_connection()
    if connection is None:
        return False
    cursor = None
    try:
        cursor = connection.cursor()
        query = """
            DELETE FROM public.enrollments
            WHERE enrollment_id = %s;
        """
        cursor.execute(query, (enrollment_id,))
        if cursor.rowcount == 0:
            connection.rollback()
            return False
        connection.commit()
        return True
    except Exception as error:
        connection.rollback()
        print("Error deleting enrollment:", error)
        return False
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()
