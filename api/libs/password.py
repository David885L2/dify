import base64
import binascii
import hashlib
import re
import secrets

password_pattern = r"^(?=.*[a-zA-Z])(?=.*\d).{8,}$"


def valid_password(password):
    # Define a regex pattern for password rules
    pattern = password_pattern
    # Check if the password matches the pattern
    if re.match(pattern, password) is not None:
        return password

    raise ValueError("Password must contain letters and numbers, and the length must be greater than 8.")


def hash_password(password_str, salt_byte):
    dk = hashlib.pbkdf2_hmac("sha256", password_str.encode("utf-8"), salt_byte, 10000)
    return binascii.hexlify(dk)


def hash_and_encode_password(password: str) -> tuple[str, str]:
    """Generate a salt, hash the password, and return base64-encoded (password_hash, salt)."""
    salt = secrets.token_bytes(16)
    base64_salt = base64.b64encode(salt).decode()
    password_hashed = hash_password(password, salt)
    base64_password_hashed = base64.b64encode(password_hashed).decode()
    return base64_password_hashed, base64_salt


def compare_password(password_str, password_hashed_base64, salt_base64):
    # compare password for login
    return hash_password(password_str, base64.b64decode(salt_base64)) == base64.b64decode(password_hashed_base64)
