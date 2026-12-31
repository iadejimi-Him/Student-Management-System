from database.db_connection import get_connection


def get_all_courses():

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                c.course_id,
                c.course_code,
                c.course_name,
                c.course_unit,
                c.department_id,
                d.department_name
            FROM public.courses c
            JOIN public.departments d
                ON c.department_id = d.department_id
            ORDER BY c.course_id;
        """

        cursor.execute(query)

        courses = cursor.fetchall()

        return courses

    except Exception:
        print("Unable to retrieve courses. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def add_course(course_code, course_name, course_unit, department_id):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO public.courses (
                course_code,
                course_name,
                course_unit,
                department_id
            )
            VALUES (%s, %s, %s, %s)
            RETURNING course_id;
        """

        cursor.execute(
            query,
            (course_code, course_name, course_unit, department_id)
        )

        course_id = cursor.fetchone()[0]

        connection.commit()

        return course_id

    except Exception:
        connection.rollback()
        print("Unable to register course. Please check the supplied information.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def get_course_by_id(course_id):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                c.course_id,
                c.course_code,
                c.course_name,
                c.course_unit,
                c.department_id,
                d.department_name
            FROM public.courses c
            JOIN public.departments d
                ON c.department_id = d.department_id
            WHERE c.course_id = %s;
        """

        cursor.execute(query, (course_id,))

        course = cursor.fetchone()

        return course

    except Exception:
        print("Unable to retrieve course information. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def update_course(course_id, course_code, course_name, course_unit, department_id):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE public.courses
            SET
                course_code = %s,
                course_name = %s,
                course_unit = %s,
                department_id = %s
            WHERE course_id = %s;
        """

        cursor.execute(
            query,
            (course_code, course_name, course_unit, department_id, course_id)
        )

        if cursor.rowcount == 0:
            connection.rollback()
            print("No course record was updated.")
            return False

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        print("Course update failed. Please check the supplied information.")
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def delete_course(course_id):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM public.courses
            WHERE course_id = %s;
        """

        cursor.execute(query, (course_id,))

        if cursor.rowcount == 0:
            connection.rollback()
            print("No course record was deleted.")
            return False

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        print("Course deletion failed. The course may have existing enrollment records.")
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
