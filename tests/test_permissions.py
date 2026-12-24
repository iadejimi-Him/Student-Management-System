
import unittest

from utils.permissions import has_permission


class TestRolePermissions(unittest.TestCase):

    def setUp(self):
        self.administrator = {
            "user_id": 1,
            "username": "admin_test",
            "role": "Administrator"
        }

        self.staff = {
            "user_id": 2,
            "username": "staff_test",
            "role": "Staff"
        }

    def test_administrator_can_delete_students(self):
        self.assertTrue(
            has_permission(self.administrator, "delete_student")
        )

    def test_staff_cannot_delete_students(self):
        self.assertFalse(
            has_permission(self.staff, "delete_student")
        )

    def test_staff_can_generate_reports(self):
        self.assertTrue(
            has_permission(self.staff, "generate_reports")
        )

    def test_administrator_can_manage_users(self):
        self.assertTrue(
            has_permission(self.administrator, "manage_users")
        )

    def test_staff_cannot_manage_users(self):
        self.assertFalse(
            has_permission(self.staff, "manage_users")
        )


if __name__ == "__main__":
    unittest.main()
