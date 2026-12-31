
from database.db_connection import get_connection



def get_all_departments():

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                department_id,
                department_name,
                department_code
            FROM public.departments
            ORDER BY department_id;
        """

        cursor.execute(query)

        departments = cursor.fetchall()

        return departments

    except Exception:
        print("Unable to retrieve departments. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()




def add_department(department_name, department_code):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO public.departments (
                department_name,
                department_code
            )
            VALUES (%s, %s)
            RETURNING department_id;
        """

        cursor.execute(query, (department_name, department_code))

        department_id = cursor.fetchone()[0]

        connection.commit()

        return department_id

    except Exception:
        connection.rollback()
        print("Unable to register department. Please check the supplied information.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def get_department_by_id(department_id):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                department_id,
                department_name,
                department_code
            FROM public.departments
            WHERE department_id = %s;
        """

        cursor.execute(query, (department_id,))

        department = cursor.fetchone()

        return department

    except Exception:
        print("Unable to retrieve department information. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def update_department(department_id, department_name, department_code):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE public.departments
            SET
                department_name = %s,
                department_code = %s
            WHERE department_id = %s;
        """

        cursor.execute(
            query,
            (department_name, department_code, department_id)
        )

        if cursor.rowcount == 0:
            connection.rollback()
            print("No department record was updated.")
            return False

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        print("Unable to update department. Please check the supplied information.")
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def delete_department(department_id):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM public.departments
            WHERE department_id = %s;
        """

        cursor.execute(query, (department_id,))

        if cursor.rowcount == 0:
            connection.rollback()
            print("No department record was deleted.")
            return False

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        print(
            "Unable to delete department. "
            "It may be linked to existing students or courses."
        )
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()