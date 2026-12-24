
import unittest
from unittest.mock import patch

from services.department_service import (
    view_all_departments,
    register_department,
    search_department,
    update_department_information,
    delete_department_record,
    manage_departments
)


class TestDepartmentService(unittest.TestCase):

    def setUp(self):
        self.department = (1, "Mechatronics Engineering", "MCE")

    # VIEW DEPARTMENTS

    @patch("services.department_service.get_all_departments", return_value=[
        (1, "Mechatronics Engineering", "MCE")
    ])
    def test_view_all_departments(self, mock_get_all):
        view_all_departments()
        mock_get_all.assert_called_once()

    @patch("services.department_service.get_all_departments", return_value=[])
    def test_view_departments_when_empty(self, mock_get_all):
        view_all_departments()
        mock_get_all.assert_called_once()

    @patch("services.department_service.get_all_departments", return_value=None)
    def test_view_departments_database_error(self, mock_get_all):
        view_all_departments()
        mock_get_all.assert_called_once()

    # REGISTER DEPARTMENT

    @patch("services.department_service.add_department", return_value=5)
    @patch("builtins.input", side_effect=["Computer Science", "CSC"])
    def test_successful_department_registration(
        self, mock_input, mock_add
    ):
        register_department()

        mock_add.assert_called_once_with("Computer Science", "CSC")

    @patch("services.department_service.add_department")
    @patch("builtins.input", return_value="")
    def test_registration_rejects_empty_name(self, mock_input, mock_add):
        register_department()
        mock_add.assert_not_called()

    @patch("services.department_service.add_department", return_value=6)
    @patch("builtins.input", side_effect=["Electrical Engineering", ""])
    def test_registration_without_optional_code(
        self, mock_input, mock_add
    ):
        register_department()

        mock_add.assert_called_once_with("Electrical Engineering", None)

    # SEARCH DEPARTMENT

    @patch("services.department_service.get_department_by_id")
    @patch("builtins.input", return_value="1")
    def test_search_existing_department(self, mock_input, mock_get):
        mock_get.return_value = self.department

        search_department()

        mock_get.assert_called_once_with(1)

    @patch("services.department_service.get_department_by_id")
    @patch("builtins.input", return_value="abc")
    def test_search_rejects_non_numeric_id(self, mock_input, mock_get):
        search_department()
        mock_get.assert_not_called()

    @patch("services.department_service.get_department_by_id", return_value=None)
    @patch("builtins.input", return_value="99")
    def test_search_department_not_found(self, mock_input, mock_get):
        search_department()
        mock_get.assert_called_once_with(99)

    # UPDATE DEPARTMENT

    @patch("services.department_service.update_department", return_value=True)
    @patch("services.department_service.get_department_by_id")
    @patch("builtins.input", side_effect=[
        "1", "Mechatronics and Systems Engineering", "MSE", "Y"
    ])
    def test_successful_department_update(
        self, mock_input, mock_get, mock_update
    ):
        mock_get.return_value = self.department

        update_department_information()

        mock_update.assert_called_once_with(
            1,
            "Mechatronics and Systems Engineering",
            "MSE"
        )

    @patch("services.department_service.update_department")
    @patch("services.department_service.get_department_by_id")
    @patch("builtins.input", side_effect=["1", "", "", "N"])
    def test_department_update_cancelled(
        self, mock_input, mock_get, mock_update
    ):
        mock_get.return_value = self.department

        update_department_information()

        mock_update.assert_not_called()

    @patch("services.department_service.get_department_by_id")
    @patch("builtins.input", return_value="abc")
    def test_update_rejects_non_numeric_id(self, mock_input, mock_get):
        update_department_information()
        mock_get.assert_not_called()

    # DELETE DEPARTMENT

    @patch("services.department_service.delete_department", return_value=True)
    @patch("services.department_service.get_department_by_id")
    @patch("builtins.input", side_effect=["1", "Y"])
    def test_successful_department_deletion(
        self, mock_input, mock_get, mock_delete
    ):
        mock_get.return_value = self.department

        delete_department_record()

        mock_delete.assert_called_once_with(1)

    @patch("services.department_service.delete_department")
    @patch("services.department_service.get_department_by_id")
    @patch("builtins.input", side_effect=["1", "N"])
    def test_department_deletion_cancelled(
        self, mock_input, mock_get, mock_delete
    ):
        mock_get.return_value = self.department

        delete_department_record()

        mock_delete.assert_not_called()

    @patch("services.department_service.delete_department", return_value=False)
    @patch("services.department_service.get_department_by_id")
    @patch("builtins.input", side_effect=["1", "Y"])
    def test_deletion_fails_when_department_is_referenced(
        self, mock_input, mock_get, mock_delete
    ):
        mock_get.return_value = self.department

        delete_department_record()

        mock_delete.assert_called_once_with(1)

    # MANAGEMENT MENU

    @patch(
        "builtins.input",
        side_effect=["invalid", "", "0"]
    )
    def test_department_menu_handles_invalid_choice(self, mock_input):
        manage_departments()


if __name__ == "__main__":
    unittest.main()
