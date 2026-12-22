
import hashlib
import hmac
import secrets
import base64


# Password hashing configuration
SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1
SALT_LENGTH = 16
HASH_LENGTH = 64


def hash_password(password):
    """Convert a plain-text password into a secure scrypt hash."""

    if not isinstance(password, str) or not password:
        raise ValueError("Password cannot be empty.")

    salt = secrets.token_bytes(SALT_LENGTH)

    password_hash = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=HASH_LENGTH
    )

    encoded_salt = base64.urlsafe_b64encode(salt).decode("ascii")
    encoded_hash = base64.urlsafe_b64encode(password_hash).decode("ascii")

    return (
        f"scrypt${SCRYPT_N}${SCRYPT_R}${SCRYPT_P}"
        f"${encoded_salt}${encoded_hash}"
    )


def verify_password(password, stored_hash):
    """Verify a password against a stored scrypt hash."""

    if not isinstance(password, str):
        return False

    if not isinstance(stored_hash, str):
        return False

    try:
        parts = stored_hash.split("$")

        if len(parts) != 6:
            return False

        algorithm, n, r, p, encoded_salt, encoded_hash = parts

        if algorithm != "scrypt":
            return False

        # Accept only the parameters used by this application.
        if (
            int(n) != SCRYPT_N
            or int(r) != SCRYPT_R
            or int(p) != SCRYPT_P
        ):
            return False

        salt = base64.b64decode(
            encoded_salt,
            altchars=b"-_",
            validate=True
        )

        expected_hash = base64.b64decode(
            encoded_hash,
            altchars=b"-_",
            validate=True
        )

        if len(salt) != SALT_LENGTH:
            return False

        if len(expected_hash) != HASH_LENGTH:
            return False

        calculated_hash = hashlib.scrypt(
            password.encode("utf-8"),
            salt=salt,
            n=SCRYPT_N,
            r=SCRYPT_R,
            p=SCRYPT_P,
            dklen=HASH_LENGTH
        )

        return hmac.compare_digest(
            calculated_hash,
            expected_hash
        )

    except (ValueError, TypeError, AttributeError):
        return False
