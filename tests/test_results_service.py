
import unittest
from unittest.mock import patch

from services.results_service import (
    register_result,
    view_all_results,
    search_result,
    update_result_service,
    delete_result_service,
    results_menu
)


class TestResultsService(unittest.TestCase):

    # ==========================================
    # REGISTER RESULT
    # ==========================================

    @patch("builtins.input", side_effect=["1", "30", "50"])
    @patch("services.results_service.add_result", return_value=10)
    def test_successful_result_registration(
        self, mock_add, mock_input
    ):
        register_result()

        mock_add.assert_called_once_with(1, 30, 50)

    @patch("builtins.input", side_effect=["0"])
    @patch("services.results_service.add_result")
    def test_registration_rejects_non_positive_enrollment_id(
        self, mock_add, mock_input
    ):
        register_result()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=["abc"])
    @patch("services.results_service.add_result")
    def test_registration_rejects_non_numeric_enrollment_id(
        self, mock_add, mock_input
    ):
        register_result()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=["1", "41"])
    @patch("services.results_service.add_result")
    def test_registration_rejects_ca_above_limit(
        self, mock_add, mock_input
    ):
        register_result()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=["1", "-1"])
    @patch("services.results_service.add_result")
    def test_registration_rejects_negative_ca_score(
        self, mock_add, mock_input
    ):
        register_result()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=["1", "30", "61"])
    @patch("services.results_service.add_result")
    def test_registration_rejects_exam_above_limit(
        self, mock_add, mock_input
    ):
        register_result()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=["1", "30", "-1"])
    @patch("services.results_service.add_result")
    def test_registration_rejects_negative_exam_score(
        self, mock_add, mock_input
    ):
        register_result()
        mock_add.assert_not_called()

    @patch("builtins.input", side_effect=["1", "30", "50"])
    @patch("services.results_service.add_result", return_value=None)
    def test_result_registration_failure(
        self, mock_add, mock_input
    ):
        register_result()
        mock_add.assert_called_once_with(1, 30, 50)

    @patch("builtins.input", side_effect=["1", "abc"])
    @patch("services.results_service.add_result")
    def test_registration_rejects_non_numeric_score(
        self, mock_add, mock_input
    ):
        register_result()
        mock_add.assert_not_called()

    # ==========================================
    # VIEW RESULTS
    # ==========================================

    @patch("services.results_service.get_all_results", return_value=[])
    def test_view_results_when_empty(self, mock_get):
        view_all_results()
        mock_get.assert_called_once()

    @patch("services.results_service.get_all_results", return_value=None)
    def test_view_results_when_no_records_returned(self, mock_get):
        view_all_results()
        mock_get.assert_called_once()

    @patch(
        "services.results_service.get_all_results",
        return_value=[
            (
                1, 1, "STU001", "Amina", "Yusuf",
                "MCE101", "Introduction to Mechatronics",
                "2025/2026", "Second", 30, 50, 80
            )
        ]
    )
    def test_view_all_results(self, mock_get):
        view_all_results()
        mock_get.assert_called_once()

    # ==========================================
    # SEARCH RESULT
    # ==========================================

    @patch("builtins.input", return_value="abc")
    @patch("services.results_service.get_result_by_id")
    def test_search_rejects_non_numeric_id(
        self, mock_get, mock_input
    ):
        search_result()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="0")
    @patch("services.results_service.get_result_by_id")
    def test_search_rejects_non_positive_id(
        self, mock_get, mock_input
    ):
        search_result()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="1")
    @patch("services.results_service.get_result_by_id", return_value=None)
    def test_search_result_not_found(
        self, mock_get, mock_input
    ):
        search_result()
        mock_get.assert_called_once_with(1)

    @patch("builtins.input", return_value="1")
    @patch(
        "services.results_service.get_result_by_id",
        return_value=(
            1, 1, "STU001", "Amina", "Yusuf",
            "MCE101", "Introduction to Mechatronics",
            "2025/2026", "Second", 30, 50, 80
        )
    )
    def test_search_result_found(self, mock_get, mock_input):
        search_result()
        mock_get.assert_called_once_with(1)

    # ==========================================
    # UPDATE RESULT
    # ==========================================

    @patch("builtins.input", return_value="abc")
    @patch("services.results_service.get_result_by_id")
    def test_update_rejects_non_numeric_id(
        self, mock_get, mock_input
    ):
        update_result_service()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="0")
    @patch("services.results_service.get_result_by_id")
    def test_update_rejects_non_positive_id(
        self, mock_get, mock_input
    ):
        update_result_service()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="1")
    @patch("services.results_service.get_result_by_id", return_value=None)
    @patch("services.results_service.update_result")
    def test_update_result_not_found(
        self, mock_update, mock_get, mock_input
    ):
        update_result_service()
        mock_get.assert_called_once_with(1)
        mock_update.assert_not_called()

    @patch("builtins.input", side_effect=["1", "30", "50"])
    @patch(
        "services.results_service.get_result_by_id",
        return_value=(
            1, 1, "STU001", "Amina", "Yusuf",
            "MCE101", "Introduction to Mechatronics",
            "2025/2026", "Second", 25, 45, 70
        )
    )
    @patch("services.results_service.update_result", return_value=True)
    def test_successful_result_update(
        self, mock_update, mock_get, mock_input
    ):
        update_result_service()
        mock_update.assert_called_once_with(1, 30, 50)

    @patch("builtins.input", side_effect=["1", "41"])
    @patch(
        "services.results_service.get_result_by_id",
        return_value=(
            1, 1, "STU001", "Amina", "Yusuf",
            "MCE101", "Introduction to Mechatronics",
            "2025/2026", "Second", 25, 45, 70
        )
    )
    @patch("services.results_service.update_result")
    def test_update_rejects_invalid_ca_score(
        self, mock_update, mock_get, mock_input
    ):
        update_result_service()
        mock_update.assert_not_called()

    @patch("builtins.input", side_effect=["1", "30", "61"])
    @patch(
        "services.results_service.get_result_by_id",
        return_value=(
            1, 1, "STU001", "Amina", "Yusuf",
            "MCE101", "Introduction to Mechatronics",
            "2025/2026", "Second", 25, 45, 70
        )
    )
    @patch("services.results_service.update_result")
    def test_update_rejects_invalid_exam_score(
        self, mock_update, mock_get, mock_input
    ):
        update_result_service()
        mock_update.assert_not_called()

    # ==========================================
    # DELETE RESULT
    # ==========================================

    @patch("builtins.input", return_value="abc")
    @patch("services.results_service.get_result_by_id")
    def test_delete_rejects_non_numeric_id(
        self, mock_get, mock_input
    ):
        delete_result_service()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="0")
    @patch("services.results_service.get_result_by_id")
    def test_delete_rejects_non_positive_id(
        self, mock_get, mock_input
    ):
        delete_result_service()
        mock_get.assert_not_called()

    @patch("builtins.input", return_value="1")
    @patch("services.results_service.get_result_by_id", return_value=None)
    @patch("services.results_service.delete_result")
    def test_delete_result_not_found(
        self, mock_delete, mock_get, mock_input
    ):
        delete_result_service()
        mock_delete.assert_not_called()

    @patch("builtins.input", side_effect=["1", "Y"])
    @patch(
        "services.results_service.get_result_by_id",
        return_value=(
            1, 1, "STU001", "Amina", "Yusuf",
            "MCE101", "Introduction to Mechatronics",
            "2025/2026", "Second", 30, 50, 80
        )
    )
    @patch("services.results_service.delete_result", return_value=True)
    def test_successful_result_deletion(
        self, mock_delete, mock_get, mock_input
    ):
        delete_result_service()
        mock_delete.assert_called_once_with(1)

    @patch("builtins.input", side_effect=["1", "N"])
    @patch(
        "services.results_service.get_result_by_id",
        return_value=(
            1, 1, "STU001", "Amina", "Yusuf",
            "MCE101", "Introduction to Mechatronics",
            "2025/2026", "Second", 30, 50, 80
        )
    )
    @patch("services.results_service.delete_result")
    def test_result_deletion_cancelled(
        self, mock_delete, mock_get, mock_input
    ):
        delete_result_service()
        mock_delete.assert_not_called()

    # ==========================================
    # RESULTS MENU
    # ==========================================

    @patch("builtins.input", return_value="0")
    def test_results_menu_exit(self, mock_input):
        results_menu()
        mock_input.assert_called_once_with("Enter your choice: ")

    @patch("builtins.input", side_effect=["invalid", "0"])
    def test_results_menu_invalid_choice(self, mock_input):
        results_menu()
        self.assertEqual(mock_input.call_count, 2)


if __name__ == "__main__":
    unittest.main()
