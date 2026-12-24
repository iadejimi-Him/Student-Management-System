
import unittest
from unittest.mock import patch

from services.auth_service import (
    login_user,
    register_user,
    manage_user_accounts
)


class TestAuthenticationService(unittest.TestCase):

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

        self.test_user = (
            1,
            "admin_test",
            "hashed_password",
            "Administrator",
            True,
            None
        )

    # ==========================
    # LOGIN TESTS
    # ==========================

    @patch("services.auth_service.verify_password", return_value=True)
    @patch("services.auth_service.get_user_by_username")
    @patch("services.auth_service.getpass", return_value="SecurePass123!")
    @patch("builtins.input", return_value="admin_test")
    def test_successful_login(
        self, mock_input, mock_getpass, mock_get_user, mock_verify
    ):
        mock_get_user.return_value = self.test_user

        result = login_user()

        self.assertEqual(result["username"], "admin_test")
        self.assertEqual(result["role"], "Administrator")

    @patch("services.auth_service.verify_password", return_value=False)
    @patch("services.auth_service.get_user_by_username")
    @patch("services.auth_service.getpass", return_value="WrongPass123!")
    @patch("builtins.input", return_value="admin_test")
    def test_login_with_wrong_password(
        self, mock_input, mock_getpass, mock_get_user, mock_verify
    ):
        mock_get_user.return_value = self.test_user

        result = login_user()

        self.assertIsNone(result)

    @patch("services.auth_service.verify_password", return_value=True)
    @patch("services.auth_service.get_user_by_username")
    @patch("services.auth_service.getpass", return_value="SecurePass123!")
    @patch("builtins.input", return_value="admin_test")
    def test_inactive_account_cannot_login(
        self, mock_input, mock_getpass, mock_get_user, mock_verify
    ):
        inactive_user = (
            1,
            "admin_test",
            "hashed_password",
            "Administrator",
            False,
            None
        )

        mock_get_user.return_value = inactive_user

        result = login_user()

        self.assertIsNone(result)

    @patch("services.auth_service.get_user_by_username", return_value=False)
    @patch("services.auth_service.getpass", return_value="SecurePass123!")
    @patch("builtins.input", return_value="admin_test")
    def test_login_database_error(
        self, mock_input, mock_getpass, mock_get_user
    ):
        result = login_user()

        self.assertIsNone(result)

    # ==========================
    # STAFF REGISTRATION TESTS
    # ==========================

    @patch("services.auth_service.create_user", return_value=7)
    @patch("services.auth_service.hash_password", return_value="hashed_password")
    @patch("services.auth_service.getpass", side_effect=[
        "SecurePass123!",
        "SecurePass123!"
    ])
    @patch("services.auth_service.get_user_by_username", return_value=None)
    @patch("builtins.input", return_value="new_staff")
    @patch("services.auth_service.require_permission", return_value=True)
    def test_successful_staff_registration(
        self, mock_permission, mock_input, mock_get_user,
        mock_getpass, mock_hash, mock_create
    ):
        result = register_user(self.administrator)

        self.assertEqual(result, 7)

        mock_create.assert_called_once_with(
            "new_staff",
            "hashed_password",
            "Staff"
        )

    @patch("services.auth_service.get_user_by_username")
    @patch("builtins.input", return_value="existing_user")
    @patch("services.auth_service.require_permission", return_value=True)
    def test_duplicate_username_rejected(
        self, mock_permission, mock_input, mock_get_user
    ):
        mock_get_user.return_value = self.test_user

        result = register_user(self.administrator)

        self.assertIsNone(result)

    @patch("services.auth_service.getpass", side_effect=[
        "SecurePass123!",
        "DifferentPass123!"
    ])
    @patch("services.auth_service.get_user_by_username", return_value=None)
    @patch("builtins.input", return_value="new_staff")
    @patch("services.auth_service.require_permission", return_value=True)
    def test_password_mismatch_rejected(
        self, mock_permission, mock_input, mock_get_user, mock_getpass
    ):
        with patch("services.auth_service.create_user") as mock_create:
            result = register_user(self.administrator)

        self.assertIsNone(result)
        mock_create.assert_not_called()

    @patch("services.auth_service.require_permission", return_value=False)
    def test_staff_cannot_register_another_user(self, mock_permission):
        result = register_user(self.staff)

        self.assertIsNone(result)

    # ==========================
    # ACCOUNT MANAGEMENT TESTS
    # ==========================

    @patch("services.auth_service.count_active_administrators", return_value=1)
    @patch("services.auth_service.get_user_by_id")
    @patch("builtins.input", side_effect=["3", "2", "0"])
    @patch("services.auth_service.require_permission", return_value=True)
    def test_last_administrator_cannot_be_deactivated(
        self, mock_permission, mock_input, mock_get_user, mock_count
    ):
        mock_get_user.return_value = (
            2,
            "another_admin",
            "Administrator",
            True,
            None
        )

        with patch("services.auth_service.update_user_status") as mock_update:
            manage_user_accounts(self.administrator)

        mock_update.assert_not_called()

    @patch("services.auth_service.get_user_by_id")
    @patch("builtins.input", side_effect=["3", "1", "0"])
    @patch("services.auth_service.require_permission", return_value=True)
    def test_user_cannot_deactivate_own_account(
        self, mock_permission, mock_input, mock_get_user
    ):
        mock_get_user.return_value = (
            1,
            "admin_test",
            "Administrator",
            True,
            None
        )

        with patch("services.auth_service.update_user_status") as mock_update:
            manage_user_accounts(self.administrator)

        mock_update.assert_not_called()

    @patch("services.auth_service.count_active_administrators", return_value=2)
    @patch("services.auth_service.get_user_by_id")
    @patch("builtins.input", side_effect=["3", "1", "0"])
    @patch("services.auth_service.require_permission", return_value=True)
    def test_user_cannot_deactivate_own_account(
        self,
        mock_permission,
        mock_input,
        mock_get_user,
        mock_admin_count
    ):
        mock_get_user.return_value = (
            1,
            "admin_test",
            "Administrator",
            True,
            None
        )

        with patch("services.auth_service.update_user_status") as mock_update:
            manage_user_accounts(self.administrator)

        mock_update.assert_not_called()


if __name__ == "__main__":
    unittest.main()
