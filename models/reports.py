
from database.db_connection import get_connection


def get_student_statistics():
    """Retrieve general statistics about the student management system."""

    conn = get_connection()

    if conn is None:
        return None

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT
                (SELECT COUNT(*) FROM students) AS total_students,
                (SELECT COUNT(*) FROM departments) AS total_departments,
                (SELECT COUNT(*) FROM courses) AS total_courses,
                (SELECT COUNT(*) FROM enrollments) AS total_enrollments;
        """

        cursor.execute(query)

        statistics = cursor.fetchone()

        return statistics

    except Exception:
        print("Unable to retrieve student statistics. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        conn.close()


def get_students_per_department():
    """Retrieve the number of students registered in each department."""

    conn = get_connection()

    if conn is None:
        return None

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT
                d.department_name,
                COUNT(s.student_id) AS total_students
            FROM departments d
            LEFT JOIN students s
                ON d.department_id = s.department_id
            GROUP BY
                d.department_id,
                d.department_name
            ORDER BY
                d.department_name;
        """

        cursor.execute(query)

        department_statistics = cursor.fetchall()

        return department_statistics

    except Exception:
        print("Unable to retrieve students per department. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        conn.close()


def get_courses_per_department():
    """Retrieve the number of courses offered by each department."""

    conn = get_connection()

    if conn is None:
        return None

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT
                d.department_name,
                COUNT(c.course_id) AS total_courses
            FROM departments d
            LEFT JOIN courses c
                ON d.department_id = c.department_id
            GROUP BY
                d.department_id,
                d.department_name
            ORDER BY
                d.department_name;
        """

        cursor.execute(query)

        course_statistics = cursor.fetchall()

        return course_statistics

    except Exception:
        print("Unable to retrieve courses per department. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        conn.close()


def get_enrollment_statistics():
    """Retrieve enrollment statistics grouped by academic year and semester."""

    conn = get_connection()

    if conn is None:
        return None

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT
                academic_year,
                semester,
                COUNT(*) AS total_enrollments
            FROM enrollments
            GROUP BY
                academic_year,
                semester
            ORDER BY
                academic_year,
                semester;
        """

        cursor.execute(query)

        enrollment_statistics = cursor.fetchall()

        return enrollment_statistics

    except Exception:
        print("Unable to retrieve enrollment statistics. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        conn.close()


def get_academic_performance_report():
    """Retrieve academic performance statistics."""

    conn = get_connection()

    if conn is None:
        return None

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT
                COUNT(*) AS total_results,
                ROUND(AVG(total_score), 2) AS average_score,
                MAX(total_score) AS highest_score,
                MIN(total_score) AS lowest_score,
                COUNT(*) FILTER (WHERE total_score >= 50) AS passed,
                COUNT(*) FILTER (WHERE total_score < 50) AS failed
            FROM results;
        """

        cursor.execute(query)

        performance_statistics = cursor.fetchone()

        return performance_statistics

    except Exception:
        print("Unable to retrieve academic performance report. Please try again.")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        conn.close()