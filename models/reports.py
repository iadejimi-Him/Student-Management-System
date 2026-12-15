
from database.db_connection import get_connection


def get_student_statistics():
    """Retrieve general statistics about the student management system."""

    conn = get_connection()

    if conn is None:
        return None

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

    except Exception as e:
        print(f"Error retrieving student statistics: {e}")
        return None

    finally:
        if conn:
            cursor.close()
            conn.close()


def get_students_per_department():
    """Retrieve the number of students registered in each department."""

    conn = get_connection()

    if conn is None:
        return None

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

    except Exception as e:
        print(f"Error retrieving students per department: {e}")
        return None

    finally:
        if conn:
            cursor.close()
            conn.close()


def get_courses_per_department():
    """Retrieve the number of courses offered by each department."""

    conn = get_connection()

    if conn is None:
        return None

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

    except Exception as e:
        print(f"Error retrieving courses per department: {e}")
        return None

    finally:
        if conn:
            cursor.close()
            conn.close()


def get_enrollment_statistics():
    """Retrieve enrollment totals by academic year and semester."""

    conn = get_connection()

    if conn is None:
        return None

    try:
        cursor = conn.cursor()

        query = """
            SELECT
                academic_year,
                semester,
                COUNT(enrollment_id) AS total_enrollments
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

    except Exception as e:
        print(f"Error retrieving enrollment statistics: {e}")
        return None

    finally:
        if conn:
            cursor.close()
            conn.close()


def get_academic_performance_report():
    """Retrieve student academic performance across enrolled courses."""

    conn = get_connection()

    if conn is None:
        return None

    try:
        cursor = conn.cursor()

        query = """
            SELECT
                s.student_number,
                s.first_name,
                s.last_name,
                d.department_name,
                c.course_code,
                c.course_name,
                e.academic_year,
                e.semester,
                r.ca_score,
                r.exam_score,
                r.total_score
            FROM results r
            INNER JOIN enrollments e
                ON r.enrollment_id = e.enrollment_id
            INNER JOIN students s
                ON e.student_id = s.student_id
            INNER JOIN courses c
                ON e.course_id = c.course_id
            INNER JOIN departments d
                ON s.department_id = d.department_id
            ORDER BY
                s.student_number,
                c.course_code;
        """

        cursor.execute(query)
        performance_records = cursor.fetchall()

        return performance_records

    except Exception as e:
        print(f"Error retrieving academic performance: {e}")
        return None

    finally:
        if conn:
            cursor.close()
            conn.close()
