
import json
import sqlite3
import hashlib
import secrets
import hmac

from modules.database import get_connection


# 1. Secure password hashing
def hash_password(password):

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )

    return (
        "pbkdf2_sha256$600000$"
        + salt.hex()
        + "$"
        + password_hash.hex()
    )


# 2. Verify password
def verify_password(password, stored_hash):

    try:
        algorithm, iterations, salt_hex, hash_hex = (
            stored_hash.split("$")
        )

        if algorithm != "pbkdf2_sha256":
            return False

        salt = bytes.fromhex(salt_hex)
        expected_hash = bytes.fromhex(hash_hex)

        actual_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            int(iterations)
        )

        return hmac.compare_digest(
            actual_hash,
            expected_hash
        )

    except (ValueError, TypeError):
        return False


# 3. Register a new user
def register_user(full_name, email, password):

    full_name = full_name.strip()
    email = email.strip().lower()

    if not full_name or not email or not password:
        return False, "All fields are required."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    connection = get_connection()
    cursor = connection.cursor()

    try:

        # Find the default User role
        cursor.execute("""
            SELECT role_id
            FROM "User Role"
            WHERE role_name = ?
        """, ("User",))

        role = cursor.fetchone()

        if role is None:
            return False, "User role not found. Initialize the database first."

        role_id = role[0]

        # Hash password
        password_hash = hash_password(password)

        # Save user in database
        cursor.execute("""
            INSERT INTO "User"
            (full_name, email, password_hash, role_id)
            VALUES (?, ?, ?, ?)
        """, (
            full_name,
            email,
            password_hash,
            role_id
        ))

        connection.commit()

        return True, "Registration successful!"

    except sqlite3.IntegrityError:
        return False, "This email is already registered."

    finally:
        connection.close()


# 4. Authenticate user login
def login_user(email, password):

    email = email.strip().lower()

    if not email or not password:
        return False, "Email and password are required."

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            SELECT
                "User".user_id,
                "User".full_name,
                "User".email,
                "User".password_hash,
                "User Role".role_name,
                "User Role".permissions

            FROM "User"

            JOIN "User Role"
            ON "User".role_id = "User Role".role_id

            WHERE "User".email = ?
        """, (email,))

        user = cursor.fetchone()

        if user is None:
            return False, "Invalid email or password."

        if not verify_password(password, user[3]):
            return False, "Invalid email or password."

        user_data = {
            "user_id": user[0],
            "full_name": user[1],
            "email": user[2],
            "role": user[4],
            "permissions": json.loads(user[5])
        }

        return True, user_data

    finally:
        connection.close()
