
import unittest
from unittest.mock import patch

from services.enrollment_service import (
    view_all_enrollments,
    register_student_for_course,
    search_enrollment,
    update_enrollment_information,
    delete_enrollment_record,
    manage_enrollments
)


class TestEnrollmentService(unittest.TestCase):

    # ==========================================
    # VIEW ENROLLMENTS
    # ==========================================

    @patch("services.enrollment_service.get_all_enrollments", return_value=[])
    def test_view_enrollments_when_empty(self, mock_get):
        view_all_enrollments()
        mock_get.assert_called_once()

    @patch("services.enrollment_service.get_all_enrollments", return_value=None)
    def test_view_enrollments_database_error(self, mock_get):
        view_all_enrollments()
        mock_get.assert_called_once()

    @patch(
        "services.enrollment_service.get_all_enrollments",
        return_value=[
            (1, "2025/2026", "Second", 1, "STU001",
             "Amina", "Yusuf", 1, "MCE101",
             "Introduction to Mechatronics")
        ]
    )
    def test_view_all_enrollments(self, mock_get):
        view_all_enrollments()
        mock_get.assert_called_once()

    # ==========================================
    # REGISTER ENROLLMENT
    # ==========================================

    @patch("builtins.input", side_effect=[
        "2025/2026", "Second", "1", "1", "Y"
    ])
    @patch("services.enrollment_service.get_student_by_id")
    @patch("services.enrollment_service.get_course_by_id")
    @patch(
        "services.enrollment_service.add_enrollment",
        return_value=10
    )
    def test_successful_enrollment_registration(
        self, mock_add, mock_course, mock_student, mock_input
    ):
        mock_student.return_value = (
            1, "STU001", "Amina", "Yusuf"
        )
        mock_course.return_value = (
            1, "MCE101", "Introduction to Mechatronics"
        )

        register_student_for_course()

        mock_student.assert_called_once_with(1)
        mock_course.assert_called_once_with(1)
        mock_add.assert_called_once_with(
            "2025/2026", "Second", 1, 1
        )

    @patch("builtins.input", side_effect=[
        "", "Second", "1", "1"
    ])
    @patch("services.enrollment_service.add_enrollment")
    def test_registration_rejects_missing_fields(
        self, mock_add, mock_input
    ):
        register_student_for_course()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=[
        "2025/2028", "Second", "1", "1"
    ])
    @patch("services.enrollment_service.get_student_by_id")
    @patch("services.enrollment_service.get_course_by_id")
    @patch("services.enrollment_service.add_enrollment")
    def test_registration_rejects_invalid_academic_year(
        self, mock_add, mock_course, mock_student, mock_input
    ):
        register_student_for_course()

        mock_student.assert_not_called()
        mock_course.assert_not_called()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=[
        "2025/2026", "Third", "1", "1"
    ])
    @patch("services.enrollment_service.get_student_by_id")
    def test_registration_rejects_invalid_semester(
        self, mock_student, mock_input
    ):
        register_student_for_course()
        mock_student.assert_not_called()

    @patch("builtins.input", side_effect=[
        "2025/2026", "Second", "abc", "1"
    ])
    @patch("services.enrollment_service.get_student_by_id")
    def test_registration_rejects_non_numeric_student_id(
        self, mock_student, mock_input
    ):
        register_student_for_course()
        mock_student.assert_not_called()

    @patch("builtins.input", side_effect=[
        "2025/2026", "Second", "0", "1"
    ])
    @patch("services.enrollment_service.get_student_by_id")
    def test_registration_rejects_non_positive_ids(
        self, mock_student, mock_input
    ):
        register_student_for_course()
        mock_student.assert_not_called()

    @patch("builtins.input", side_effect=[
        "2025/2026", "Second", "1", "1"
    ])
    @patch(
        "services.enrollment_service.get_student_by_id",
        return_value=None
    )
    @patch("services.enrollment_service.get_course_by_id")
    @patch("services.enrollment_service.add_enrollment")
    def test_registration_rejects_nonexistent_student(
        self, mock_add, mock_course, mock_student, mock_input
    ):
        register_student_for_course()
        mock_course.assert_not_called()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=[
        "2025/2026", "Second", "1", "1"
    ])
    @patch(
        "services.enrollment_service.get_student_by_id",
        return_value=(1, "STU001", "Amina", "Yusuf")
    )
    @patch(
        "services.enrollment_service.get_course_by_id",
        return_value=None
    )
    @patch("services.enrollment_service.add_enrollment")
    def test_registration_rejects_nonexistent_course(
        self, mock_add, mock_course, mock_student, mock_input
    ):
        register_student_for_course()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=[
        "2025/2026", "Second", "1", "1", "Y"
    ])
    @patch(
        "services.enrollment_service.get_student_by_id",
        return_value=(1, "STU001", "Amina", "Yusuf")
    )
    @patch(
        "services.enrollment_service.get_course_by_id",
        return_value=(1, "MCE101", "Introduction to Mechatronics")
    )
    @patch(
        "services.enrollment_service.add_enrollment",
        return_value=None
    )
    def test_enrollment_registration_failure(
        self, mock_add, mock_course, mock_student, mock_input
    ):
        register_student_for_course()
        mock_add.assert_called_once()

    @patch("builtins.input", side_effect=[
        "2025/2026", "Second", "1", "1", "N"
    ])
    @patch(
        "services.enrollment_service.get_student_by_id",
        return_value=(1, "STU001", "Amina", "Yusuf")
    )
    @patch(
        "services.enrollment_service.get_course_by_id",
        return_value=(1, "MCE101", "Introduction to Mechatronics")
    )
    @patch("services.enrollment_service.add_enrollment")
    def test_enrollment_registration_cancelled(
        self, mock_add, mock_course, mock_student, mock_input
    ):
        register_student_for_course()
        mock_add.assert_not_called()

    # ==========================================
    # SEARCH ENROLLMENT
    # ==========================================

    @patch("builtins.input", return_value="abc")
    @patch("services.enrollment_service.get_enrollment_by_id")
    def test_search_rejects_non_numeric_id(
        self, mock_get, mock_input
    ):
        search_enrollment()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="0")
    @patch("services.enrollment_service.get_enrollment_by_id")
    def test_search_rejects_non_positive_id(
        self, mock_get, mock_input
    ):
        search_enrollment()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="1")
    @patch(
        "services.enrollment_service.get_enrollment_by_id",
        return_value=None
    )
    def test_search_enrollment_not_found(
        self, mock_get, mock_input
    ):
        search_enrollment()
        mock_get.assert_called_once_with(1)

    # ==========================================
    # UPDATE ENROLLMENT
    # ==========================================

    @patch("builtins.input", return_value="abc")
    @patch("services.enrollment_service.get_enrollment_by_id")
    def test_update_rejects_non_numeric_id(
        self, mock_get, mock_input
    ):
        update_enrollment_information()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="0")
    @patch("services.enrollment_service.get_enrollment_by_id")
    def test_update_rejects_non_positive_id(
        self, mock_get, mock_input
    ):
        update_enrollment_information()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="1")
    @patch(
        "services.enrollment_service.get_enrollment_by_id",
        return_value=None
    )
    def test_update_enrollment_not_found(
        self, mock_get, mock_input
    ):
        update_enrollment_information()
        mock_get.assert_called_once_with(1)

    # ==========================================
    # DELETE ENROLLMENT
    # ==========================================

    @patch("builtins.input", return_value="abc")
    @patch("services.enrollment_service.get_enrollment_by_id")
    def test_delete_rejects_non_numeric_id(
        self, mock_get, mock_input
    ):
        delete_enrollment_record()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="0")
    @patch("services.enrollment_service.get_enrollment_by_id")
    def test_delete_rejects_non_positive_id(
        self, mock_get, mock_input
    ):
        delete_enrollment_record()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="1")
    @patch(
        "services.enrollment_service.get_enrollment_by_id",
        return_value=None
    )
    def test_delete_enrollment_not_found(
        self, mock_get, mock_input
    ):
        delete_enrollment_record()
        mock_get.assert_called_once_with(1)


if __name__ == "__main__":
    unittest.main()
