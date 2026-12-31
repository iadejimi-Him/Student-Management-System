
from database.db_connection import get_connection
from psycopg2 import errors


def get_all_results():

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                r.result_id,
                r.enrollment_id,
                s.student_number,
                s.first_name,
                s.last_name,
                c.course_code,
                c.course_name,
                e.academic_year,
                e.semester,
                r.ca_score,
                r.exam_score,
                r.total_score
            FROM public.results r
            JOIN public.enrollments e
                ON r.enrollment_id = e.enrollment_id
            JOIN public.students s
                ON e.student_id = s.student_id
            JOIN public.courses c
                ON e.course_id = c.course_id
            ORDER BY r.result_id;
        """

        cursor.execute(query)

        results = cursor.fetchall()

        return results

    except Exception:
        print("Unable to retrieve results. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def add_result(enrollment_id, ca_score, exam_score):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO public.results (
                enrollment_id,
                ca_score,
                exam_score
            )
            VALUES (%s, %s, %s)
            RETURNING result_id;
        """

        cursor.execute(
            query,
            (enrollment_id, ca_score, exam_score)
        )

        result_id = cursor.fetchone()[0]

        connection.commit()

        return result_id

    except errors.UniqueViolation:
        connection.rollback()
        print("A result already exists for this enrollment.")
        return None

    except Exception:
        connection.rollback()
        print("Result registration failed. Please check the supplied information.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def get_result_by_id(result_id):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                r.result_id,
                r.enrollment_id,
                s.student_number,
                s.first_name,
                s.last_name,
                c.course_code,
                c.course_name,
                e.academic_year,
                e.semester,
                r.ca_score,
                r.exam_score,
                r.total_score
            FROM public.results r
            JOIN public.enrollments e
                ON r.enrollment_id = e.enrollment_id
            JOIN public.students s
                ON e.student_id = s.student_id
            JOIN public.courses c
                ON e.course_id = c.course_id
            WHERE r.result_id = %s;
        """

        cursor.execute(query, (result_id,))

        result = cursor.fetchone()

        return result

    except Exception:
        print("Unable to retrieve result information. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def update_result(result_id, ca_score, exam_score):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE public.results
            SET
                ca_score = %s,
                exam_score = %s
            WHERE result_id = %s
            RETURNING result_id;
        """

        cursor.execute(
            query,
            (ca_score, exam_score, result_id)
        )

        updated_result = cursor.fetchone()

        if updated_result is None:
            connection.rollback()
            print("No result record was updated.")
            return False

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        print("Result update failed. Please check the supplied information.")
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def delete_result(result_id):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM public.results
            WHERE result_id = %s
            RETURNING result_id;
        """

        cursor.execute(query, (result_id,))

        deleted_result = cursor.fetchone()

        if deleted_result is None:
            connection.rollback()
            print("No result record was deleted.")
            return False

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        print("Result deletion failed. Please try again.")
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
