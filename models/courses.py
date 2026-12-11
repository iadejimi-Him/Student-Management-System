from database.db_connection import get_connection


def get_all_courses():
    connection = None
    cursor = None

    try:
        # Establish database connection
        connection = get_connection()

        if connection is None:
            return None

        # Create database cursor
        cursor = connection.cursor()

        # Retrieve all courses with their department names
        query = """
            SELECT
                c.course_id,
                c.course_code,
                c.course_name,
                c.course_unit,
                c.department_id,
                d.department_name
            FROM courses c
            JOIN departments d
                ON c.department_id = d.department_id
            ORDER BY c.course_id;
        """

        cursor.execute(query)

        # Fetch all matching records
        courses = cursor.fetchall()

        return courses

    except Exception as e:
        print(f"Error retrieving courses: {e}")
        return None

    finally:
        if cursor:
            cursor.close()

        if connection:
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

    except Exception as error:
        connection.rollback()
        print("Error adding course:", error)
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

    except Exception as error:
        print("Error retrieving course:", error)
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
            return False

        connection.commit()

        return True

    except Exception as error:
        connection.rollback()
        print("Error updating course:", error)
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
            return False

        connection.commit()

        return True

    except Exception as error:
        connection.rollback()
        print("Error deleting course:", error)
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
