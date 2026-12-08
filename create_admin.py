
from getpass import getpass

from modules.database import get_connection
from modules.authentication import hash_password


print("===== CREATE ADMIN ACCOUNT =====")

full_name = input("Enter admin full name: ").strip()
email = input("Enter admin email: ").strip().lower()
password = getpass("Enter admin password: ")
confirm_password = getpass("Confirm admin password: ")

if not full_name or not email or not password:
    print("All fields are required.")

elif len(password) < 8:
    print("Password must contain at least 8 characters.")

elif password != confirm_password:
    print("Passwords do not match.")

else:
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT role_id
            FROM "User Role"
            WHERE role_name = 'Admin'
        """)

        role = cursor.fetchone()

        if role is None:
            print("Admin role not found. Initialize the database first.")

        else:
            password_hash = hash_password(password)

            cursor.execute("""
                INSERT INTO "User"
                (full_name, email, password_hash, role_id)
                VALUES (?, ?, ?, ?)
            """, (
                full_name,
                email,
                password_hash,
                role[0]
            ))

            connection.commit()
            print("Admin account created successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        connection.close()
