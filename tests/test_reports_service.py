import unittest
from unittest.mock import patch

from services.reports_service import (
    display_general_statistics,
    display_students_per_department,
    display_courses_per_department,
    display_enrollment_statistics,
    display_academic_performance,
    generate_reports
)


class TestReportsService(unittest.TestCase):

    @patch("services.reports_service.get_student_statistics")
    def test_general_statistics_success(self, mock_statistics):
        mock_statistics.return_value = (16, 10, 30, 5)

        with patch("builtins.print") as mock_print:
            display_general_statistics()

        self.assertTrue(mock_print.called)

    @patch("services.reports_service.get_student_statistics")
    def test_general_statistics_failure(self, mock_statistics):
        mock_statistics.return_value = None

        with patch("builtins.print") as mock_print:
            display_general_statistics()

        mock_print.assert_any_call(
            "Unable to retrieve general statistics."
        )

    @patch("services.reports_service.get_students_per_department")
    def test_students_per_department_success(self, mock_statistics):
        mock_statistics.return_value = [
            ("Mechatronics", 5),
            ("Computer Science", 1)
        ]

        with patch("builtins.print") as mock_print:
            display_students_per_department()

        self.assertTrue(mock_print.called)

    @patch("services.reports_service.get_students_per_department")
    def test_students_per_department_failure(self, mock_statistics):
        mock_statistics.return_value = None

        with patch("builtins.print") as mock_print:
            display_students_per_department()

        mock_print.assert_any_call(
            "Unable to retrieve student statistics."
        )

    @patch("services.reports_service.get_courses_per_department")
    def test_courses_per_department_success(self, mock_statistics):
        mock_statistics.return_value = [
            ("Mechatronics", 5),
            ("Computer Science", 1)
        ]

        with patch("builtins.print") as mock_print:
            display_courses_per_department()

        mock_print.assert_any_call("Mechatronics: 5 courses")
        mock_print.assert_any_call("Computer Science: 1 course")

    @patch("services.reports_service.get_courses_per_department")
    def test_courses_per_department_empty(self, mock_statistics):
        mock_statistics.return_value = []

        with patch("builtins.print") as mock_print:
            display_courses_per_department()

        self.assertTrue(mock_print.called)

    @patch("services.reports_service.get_courses_per_department")
    def test_courses_per_department_failure(self, mock_statistics):
        mock_statistics.return_value = None

        with patch("builtins.print") as mock_print:
            display_courses_per_department()

        mock_print.assert_any_call(
            "Unable to retrieve course statistics."
        )

    @patch("services.reports_service.get_enrollment_statistics")
    def test_enrollment_statistics_success(self, mock_statistics):
        mock_statistics.return_value = [
            ("2025/2026", "First", 3),
            ("2025/2026", "Second", 2)
        ]

        with patch("builtins.print") as mock_print:
            display_enrollment_statistics()

        self.assertTrue(mock_print.called)

    @patch("services.reports_service.get_enrollment_statistics")
    def test_enrollment_statistics_failure(self, mock_statistics):
        mock_statistics.return_value = None

        with patch("builtins.print") as mock_print:
            display_enrollment_statistics()

        mock_print.assert_any_call(
            "Unable to retrieve enrollment statistics."
        )

    @patch("services.reports_service.get_academic_performance_report")
    def test_academic_performance_success(self, mock_report):
        mock_report.return_value = [
            (1, 1, "Amina", "Yusuf", "MCE101",
             "Introduction to Mechatronics", 30, 50, 80,
             "A", "Excellent")
        ]

        with patch("builtins.print") as mock_print:
            display_academic_performance()

        self.assertTrue(mock_print.called)

    @patch("services.reports_service.get_academic_performance_report")
    def test_academic_performance_failure(self, mock_report):
        mock_report.return_value = None

        with patch("builtins.print") as mock_print:
            display_academic_performance()

        mock_print.assert_any_call(
            "Unable to retrieve academic performance records."
        )

    @patch("builtins.input", side_effect=["0"])
    @patch("builtins.print")
    def test_generate_reports_exit(self, mock_print, mock_input):
        generate_reports()

        mock_input.assert_called_once()

    @patch("services.reports_service.display_general_statistics")
    @patch("builtins.input", side_effect=["1", "", "0"])
    @patch("builtins.print")
    def test_generate_reports_general_statistics(
        self, mock_print, mock_input, mock_display
    ):
        generate_reports()

        mock_display.assert_called_once()

    @patch("builtins.input", side_effect=["invalid", "", "0"])
    @patch("builtins.print")
    def test_generate_reports_invalid_choice(self, mock_print, mock_input):
        generate_reports()

        mock_print.assert_any_call("Invalid choice. Please try again.")


if __name__ == "__main__":
    unittest.main()