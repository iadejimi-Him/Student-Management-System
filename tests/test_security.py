
import unittest

from utils.security import hash_password, verify_password


class TestPasswordSecurity(unittest.TestCase):

    def setUp(self):
        """Prepare a password and its hash for each test."""

        self.password = "SecurePass123!"
        self.password_hash = hash_password(self.password)

    def test_password_hash_is_generated(self):
        """A password hash should be generated successfully."""

        self.assertIsInstance(self.password_hash, str)
        self.assertTrue(self.password_hash.startswith("scrypt$"))

    def test_correct_password_verification(self):
        """The correct password should return True."""

        result = verify_password(
            self.password,
            self.password_hash
        )

        self.assertTrue(result)

    def test_incorrect_password_verification(self):
        """An incorrect password should return False."""

        result = verify_password(
            "WrongPassword123!",
            self.password_hash
        )

        self.assertFalse(result)

    def test_malformed_password_hash(self):
        """A malformed password hash should return False."""

        result = verify_password(
            self.password,
            "invalid_hash"
        )

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
