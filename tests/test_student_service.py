
import unittest
from unittest.mock import patch

from services.student_service import (
    register_new_student,
    view_all_students,
    search_for_student,
    update_student_information,
    delete_student_record
)


class TestStudentService(unittest.TestCase):

    def setUp(self):
        self.student = (
            1,
            "ATBU/2025/001",
            "Amina",
            "Yusuf",
            "amina@example.com",
            2,
            "Female",
            "2002-05-10"
        )

    # REGISTRATION TESTS

    @patch("services.student_service.register_student", return_value=10)
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001",
        "Amina",
        "Yusuf",
        "amina@example.com",
        "2",
        "Female",
        "2002-05-10"
    ])
    def test_successful_student_registration(self, mock_input, mock_register):
        register_new_student()

        mock_register.assert_called_once_with(
            "ATBU/2025/001",
            "Amina",
            "Yusuf",
            "amina@example.com",
            2,
            "Female",
            "2002-05-10"
        )

    @patch("services.student_service.register_student")
    @patch("builtins.input", side_effect=[
        "", "Amina", "Yusuf", "", "2", "Female", ""
    ])
    def test_registration_rejects_missing_required_fields(
        self, mock_input, mock_register
    ):
        register_new_student()

        mock_register.assert_not_called()

    @patch("services.student_service.register_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001", "Amina", "Yusuf", "", "abc", "Female", ""
    ])
    def test_registration_rejects_non_numeric_department(
        self, mock_input, mock_register
    ):
        register_new_student()

        mock_register.assert_not_called()

    @patch("services.student_service.register_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001", "Amina", "Yusuf", "", "2", "Unknown", ""
    ])
    def test_registration_rejects_invalid_gender(
        self, mock_input, mock_register
    ):
        register_new_student()

        mock_register.assert_not_called()

    @patch("services.student_service.register_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/002", "John", "Doe", "", "0", "Male", ""
    ])
    def test_registration_rejects_zero_department_id(
        self, mock_input, mock_register
    ):
        register_new_student()

        mock_register.assert_not_called()

    @patch("services.student_service.register_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/003", "Jane", "Doe", "", "-2", "Female", ""
    ])
    def test_registration_rejects_negative_department_id(
        self, mock_input, mock_register
    ):
        register_new_student()

        mock_register.assert_not_called()

    # VIEW STUDENTS TESTS

    @patch("services.student_service.get_all_students", return_value=[])
    def test_view_students_when_database_is_empty(self, mock_get_all):
        view_all_students()

        mock_get_all.assert_called_once()

    @patch("services.student_service.get_all_students")
    def test_view_all_students(self, mock_get_all):
        mock_get_all.return_value = [self.student]

        view_all_students()

        mock_get_all.assert_called_once()

    # SEARCH TESTS

    @patch("services.student_service.search_student")
    @patch("builtins.input", return_value="ATBU/2025/001")
    def test_search_existing_student(self, mock_input, mock_search):
        mock_search.return_value = self.student

        search_for_student()

        mock_search.assert_called_once_with("ATBU/2025/001")

    @patch("services.student_service.search_student")
    @patch("builtins.input", return_value="ATBU/2025/999")
    def test_search_student_not_found(self, mock_input, mock_search):
        mock_search.return_value = None

        search_for_student()

        mock_search.assert_called_once_with("ATBU/2025/999")

    # UPDATE TESTS

    @patch("services.student_service.search_student")
    @patch("services.student_service.update_student", return_value=True)
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001", "1", "Fatima"
    ])
    def test_successful_student_name_update(
        self, mock_input, mock_update, mock_search
    ):
        updated_student = (
            1,
            "ATBU/2025/001",
            "Fatima",
            "Yusuf",
            "amina@example.com",
            2,
            "Female",
            "2002-05-10"
        )

        mock_search.side_effect = [self.student, updated_student]

        update_student_information()

        mock_update.assert_called_once_with(
            "ATBU/2025/001", "first_name", "Fatima"
        )

    @patch("services.student_service.search_student")
    @patch("services.student_service.update_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001", "1", "Fatima"
    ])
    def test_update_success_when_follow_up_search_fails(
        self, mock_input, mock_update, mock_search
    ):
        mock_search.side_effect = [self.student, None]
        mock_update.return_value = True

        update_student_information()

        mock_update.assert_called_once_with(
            "ATBU/2025/001", "first_name", "Fatima"
        )

        self.assertEqual(mock_search.call_count, 2)

    @patch("services.student_service.search_student")
    @patch("services.student_service.update_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001", "5", "Unknown"
    ])
    def test_update_rejects_invalid_gender(
        self, mock_input, mock_update, mock_search
    ):
        mock_search.return_value = self.student

        update_student_information()

        mock_update.assert_not_called()

    @patch("services.student_service.search_student")
    @patch("services.student_service.update_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001", "6", "10/05/2002"
    ])
    def test_update_rejects_invalid_date(
        self, mock_input, mock_update, mock_search
    ):
        mock_search.return_value = self.student

        update_student_information()

        mock_update.assert_not_called()

    @patch("services.student_service.search_student")
    @patch("services.student_service.update_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001", "9"
    ])
    def test_update_rejects_invalid_field_choice(
        self, mock_input, mock_update, mock_search
    ):
        mock_search.return_value = self.student

        update_student_information()

        mock_update.assert_not_called()

    @patch("services.student_service.search_student")
    @patch("services.student_service.update_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001", "4", "0"
    ])
    def test_update_rejects_zero_department_id(
        self, mock_input, mock_update, mock_search
    ):
        mock_search.return_value = self.student

        update_student_information()

        mock_update.assert_not_called()

    @patch("services.student_service.search_student")
    @patch("services.student_service.update_student")
    @patch("builtins.input", side_effect=[
        "ATBU/2025/001", "4", "-2"
    ])
    def test_update_rejects_negative_department_id(
        self, mock_input, mock_update, mock_search
    ):
        mock_search.return_value = self.student

        update_student_information()

        mock_update.assert_not_called()

    # DELETE TESTS

    @patch("services.student_service.delete_student", return_value=True)
    @patch("services.student_service.search_student")
    @patch("builtins.input", side_effect=["ATBU/2025/001", "Y"])
    def test_successful_student_deletion(
        self, mock_input, mock_search, mock_delete
    ):
        mock_search.return_value = self.student

        delete_student_record()

        mock_delete.assert_called_once_with("ATBU/2025/001")

    @patch("services.student_service.delete_student")
    @patch("services.student_service.search_student")
    @patch("builtins.input", side_effect=["ATBU/2025/001", "N"])
    def test_student_deletion_cancelled(
        self, mock_input, mock_search, mock_delete
    ):
        mock_search.return_value = self.student

        delete_student_record()

        mock_delete.assert_not_called()

    @patch("services.student_service.delete_student")
    @patch("services.student_service.search_student", return_value=None)
    @patch("builtins.input", return_value="ATBU/2025/999")
    def test_delete_student_not_found(
        self, mock_input, mock_search, mock_delete
    ):
        delete_student_record()

        mock_delete.assert_not_called()


if __name__ == "__main__":
    unittest.main()
