
import unittest
from unittest.mock import patch

from services.course_service import (
    view_all_courses,
    register_course,
    search_course,
    update_course_information,
    delete_course_record,
    manage_courses
)


class TestCourseService(unittest.TestCase):

    def setUp(self):
        self.course = (
            1,
            "MCE101",
            "Introduction to Mechatronics",
            3,
            1,
            "Mechatronics Engineering"
        )

    # VIEW COURSES

    @patch("services.course_service.get_all_courses")
    def test_view_all_courses(self, mock_get_all):
        mock_get_all.return_value = [self.course]

        view_all_courses()

        mock_get_all.assert_called_once()

    @patch("services.course_service.get_all_courses", return_value=[])
    def test_view_courses_when_empty(self, mock_get_all):
        view_all_courses()
        mock_get_all.assert_called_once()

    @patch("services.course_service.get_all_courses", return_value=None)
    def test_view_courses_database_error(self, mock_get_all):
        view_all_courses()
        mock_get_all.assert_called_once()

    # REGISTER COURSE

    @patch("services.course_service.add_course", return_value=10)
    @patch(
        "services.course_service.get_department_by_id",
        return_value=(1, "Mechatronics Engineering", "MCE")
    )
    @patch(
        "builtins.input",
        side_effect=["MCE201", "Engineering Mathematics", "3", "1"]
    )
    def test_successful_course_registration(
        self, mock_input, mock_department, mock_add
    ):
        register_course()

        mock_department.assert_called_once_with(1)
        mock_add.assert_called_once_with(
            "MCE201",
            "Engineering Mathematics",
            3,
            1
        )

    @patch("services.course_service.add_course")
    @patch("builtins.input", return_value="")
    def test_registration_rejects_empty_course_code(
        self, mock_input, mock_add
    ):
        register_course()
        mock_add.assert_not_called()

    @patch("services.course_service.add_course")
    @patch(
        "builtins.input",
        side_effect=["TOOLONGCOURSE", "Engineering Mathematics"]
    )
    def test_registration_rejects_long_course_code(
        self, mock_input, mock_add
    ):
        register_course()
        mock_add.assert_not_called()

    @patch("services.course_service.add_course")
    @patch(
        "builtins.input",
        side_effect=["MCE201", "",]
    )
    def test_registration_rejects_empty_course_name(
        self, mock_input, mock_add
    ):
        register_course()
        mock_add.assert_not_called()

    @patch("services.course_service.add_course")
    @patch(
        "builtins.input",
        side_effect=["MCE201", "Engineering Mathematics", "abc"]
    )
    def test_registration_rejects_non_numeric_course_unit(
        self, mock_input, mock_add
    ):
        register_course()
        mock_add.assert_not_called()

    @patch("services.course_service.add_course")
    @patch(
        "builtins.input",
        side_effect=["MCE201", "Engineering Mathematics", "7"]
    )
    def test_registration_rejects_course_unit_above_six(
        self, mock_input, mock_add
    ):
        register_course()
        mock_add.assert_not_called()

    @patch("services.course_service.add_course")
    @patch(
        "builtins.input",
        side_effect=["MCE201", "Engineering Mathematics", "0"]
    )
    def test_registration_rejects_course_unit_below_one(
        self, mock_input, mock_add
    ):
        register_course()
        mock_add.assert_not_called()

    @patch("services.course_service.add_course")
    @patch(
        "builtins.input",
        side_effect=["MCE201", "Engineering Mathematics", "3", "abc"]
    )
    def test_registration_rejects_non_numeric_department_id(
        self, mock_input, mock_add
    ):
        register_course()
        mock_add.assert_not_called()

    @patch("services.course_service.add_course")
    @patch(
        "services.course_service.get_department_by_id",
        return_value=None
    )
    @patch(
        "builtins.input",
        side_effect=["MCE201", "Engineering Mathematics", "3", "99"]
    )
    def test_registration_rejects_nonexistent_department(
        self, mock_input, mock_department, mock_add
    ):
        register_course()

        mock_department.assert_called_once_with(99)
        mock_add.assert_not_called()

    # SEARCH COURSE

    @patch(
        "services.course_service.get_course_by_id",
        return_value=(
            1,
            "MCE101",
            "Introduction to Mechatronics",
            3,
            1,
            "Mechatronics Engineering"
        )
    )
    @patch("builtins.input", return_value="1")
    def test_search_existing_course(self, mock_input, mock_get):
        search_course()
        mock_get.assert_called_once_with(1)

    @patch("services.course_service.get_course_by_id")
    @patch("builtins.input", return_value="abc")
    def test_search_rejects_non_numeric_course_id(
        self, mock_input, mock_get
    ):
        search_course()
        mock_get.assert_not_called()

    @patch(
        "services.course_service.get_course_by_id",
        return_value=None
    )
    @patch("builtins.input", return_value="99")
    def test_search_course_not_found(self, mock_input, mock_get):
        search_course()
        mock_get.assert_called_once_with(99)

    # UPDATE COURSE

    @patch("services.course_service.update_course", return_value=True)
    @patch(
        "services.course_service.get_course_by_id",
        return_value=(
            1, "MCE101", "Introduction to Mechatronics",
            3, 1, "Mechatronics Engineering"
        )
    )
    @patch(
        "builtins.input",
        side_effect=["1", "MCE102", "Advanced Mechatronics", "4", "1", "Y"]
    )
    def test_successful_course_update(
        self, mock_input, mock_get, mock_update
    ):
        update_course_information()

        mock_update.assert_called_once_with(
            1, "MCE102", "Advanced Mechatronics", 4, 1
        )

    @patch("services.course_service.update_course")
    @patch("services.course_service.get_course_by_id")
    @patch("builtins.input", return_value="abc")
    def test_update_rejects_non_numeric_course_id(
        self, mock_input, mock_get, mock_update
    ):
        update_course_information()
        mock_get.assert_not_called()
        mock_update.assert_not_called()

    @patch("services.course_service.update_course")
    @patch(
        "services.course_service.get_course_by_id",
        return_value=None
    )
    @patch("builtins.input", return_value="99")
    def test_update_course_not_found(
        self, mock_input, mock_get, mock_update
    ):
        update_course_information()
        mock_get.assert_called_once_with(99)
        mock_update.assert_not_called()

    @patch("services.course_service.update_course")
    @patch(
        "services.course_service.get_course_by_id",
        return_value=(
            1, "MCE101", "Introduction to Mechatronics",
            3, 1, "Mechatronics Engineering"
        )
    )
    @patch(
        "builtins.input",
        side_effect=["1", "", "", "", "", "N"]
    )
    def test_update_course_cancelled(
        self, mock_input, mock_get, mock_update
    ):
        update_course_information()
        mock_update.assert_not_called()

    # DELETE COURSE

    @patch("services.course_service.delete_course", return_value=True)
    @patch(
        "services.course_service.get_course_by_id",
        return_value=(
            1, "MCE101", "Introduction to Mechatronics",
            3, 1, "Mechatronics Engineering"
        )
    )
    @patch("builtins.input", side_effect=["1", "Y"])
    def test_successful_course_deletion(
        self, mock_input, mock_get, mock_delete
    ):
        delete_course_record()

        mock_delete.assert_called_once_with(1)

    @patch("services.course_service.delete_course")
    @patch(
        "services.course_service.get_course_by_id",
        return_value=None
    )
    @patch("builtins.input", return_value="99")
    def test_delete_course_not_found(
        self, mock_input, mock_get, mock_delete
    ):
        delete_course_record()
        mock_delete.assert_not_called()

    @patch("services.course_service.delete_course")
    @patch(
        "services.course_service.get_course_by_id",
        return_value=(
            1, "MCE101", "Introduction to Mechatronics",
            3, 1, "Mechatronics Engineering"
        )
    )
    @patch("builtins.input", side_effect=["1", "N"])
    def test_course_deletion_cancelled(
        self, mock_input, mock_get, mock_delete
    ):
        delete_course_record()
        mock_delete.assert_not_called()

    @patch("services.course_service.delete_course", return_value=False)
    @patch(
        "services.course_service.get_course_by_id",
        return_value=(
            1, "MCE101", "Introduction to Mechatronics",
            3, 1, "Mechatronics Engineering"
        )
    )
    @patch("builtins.input", side_effect=["1", "Y"])
    def test_course_deletion_fails_with_existing_enrollments(
        self, mock_input, mock_get, mock_delete
    ):
        delete_course_record()
        mock_delete.assert_called_once_with(1)
