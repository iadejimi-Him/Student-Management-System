
from database.db_connection import get_connection


def create_user(username, password_hash, role):
    """Create a new system user."""

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO public.users (username, password_hash, role)
            VALUES (%s, %s, %s)
            RETURNING user_id;
        """

        cursor.execute(query, (username, password_hash, role))

        user_id = cursor.fetchone()[0]

        connection.commit()

        return user_id

    except Exception as error:
        connection.rollback()
        print("User creation failed:", error)
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()



def get_user_by_username(username):
    """Retrieve a system user using their username.

    Returns:
        tuple: User record if found.
        None: Username does not exist.
        False: Database connection or query failure.
    """

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT user_id, username, password_hash,
                   role, is_active, created_at
            FROM public.users
            WHERE username = %s;
        """

        cursor.execute(query, (username,))

        return cursor.fetchone()

    except Exception as error:
        print("Unable to retrieve user:", error)
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()



def get_user_by_id(user_id):
    """Retrieve a system user using their ID."""

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT user_id, username, role, is_active, created_at
            FROM public.users
            WHERE user_id = %s;
        """

        cursor.execute(query, (user_id,))

        return cursor.fetchone()

    except Exception as error:
        print("Unable to retrieve user:", error)
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def get_all_users():
    """Retrieve all registered system users."""

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT user_id, username, role, is_active, created_at
            FROM public.users
            ORDER BY user_id;
        """

        cursor.execute(query)

        return cursor.fetchall()

    except Exception as error:
        print("Unable to retrieve users:", error)
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def update_user_status(user_id, is_active):
    """Activate or deactivate a system user."""

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE public.users
            SET is_active = %s
            WHERE user_id = %s;
        """

        cursor.execute(query, (is_active, user_id))

        if cursor.rowcount == 0:
            connection.rollback()
            return False

        connection.commit()
        return True

    except Exception as error:
        connection.rollback()
        print("Unable to update user status:", error)
        return False

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def administrator_exists():
    """Check whether an Administrator account already exists."""

    connection = get_connection()

    if connection is None:
        return True

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT EXISTS (
                SELECT 1
                FROM public.users
                WHERE role = 'Administrator'
            );
        """

        cursor.execute(query)

        return cursor.fetchone()[0]

    except Exception as error:
        print("Unable to check administrator account:", error)
        return True

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def count_active_administrators():
    """Count active Administrator accounts."""

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT COUNT(*)
            FROM public.users
            WHERE role = 'Administrator'
            AND is_active = TRUE;
        """

        cursor.execute(query)

        return cursor.fetchone()[0]

    except Exception as error:
        print("Unable to count active Administrators:", error)
        return None

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
