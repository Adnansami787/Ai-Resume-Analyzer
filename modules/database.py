
import sqlite3
from pathlib import Path


# ==========================================
# DATABASE LOCATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "data" / "resume_analyzer.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():

    DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# ==========================================
# INITIALIZE DATABASE TABLES
# ==========================================

def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    # 1. Company table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Company (
            company_id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT NOT NULL,
            email TEXT UNIQUE,
            address TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 2. User Role table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "User Role" (
            role_id INTEGER PRIMARY KEY AUTOINCREMENT,
            role_name TEXT NOT NULL UNIQUE,
            permissions TEXT NOT NULL
        )
    """)

    # 3. User table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "User" (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            company_id INTEGER,
            role_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (company_id)
                REFERENCES Company(company_id),

            FOREIGN KEY (role_id)
                REFERENCES "User Role"(role_id)
        )
    """)

    connection.commit()
    connection.close()

    print("Database and all three tables created successfully!")


# ==========================================
# INSERT DEFAULT USER ROLES
# ==========================================

def insert_default_roles():

    connection = get_connection()
    cursor = connection.cursor()

    roles = [
        (
            "Admin",
            '["manage_users", "manage_companies", "analyze_resume", "view_reports"]'
        ),
        (
            "User",
            '["analyze_resume", "view_reports"]'
        )
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO "User Role"
        (role_name, permissions)
        VALUES (?, ?)
    """, roles)

    connection.commit()
    connection.close()

    print("Default Admin and User roles inserted successfully!")


# ==========================================
# GET ALL REGISTERED USERS
# ==========================================

def get_all_users():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            "User".user_id,
            "User".full_name,
            "User".email,
            "User Role".role_name,
            "User".created_at

        FROM "User"

        JOIN "User Role"
        ON "User".role_id = "User Role".role_id

        ORDER BY "User".user_id DESC
    """)

    users = cursor.fetchall()

    connection.close()

    return users


# ==========================================
# GET ALL COMPANIES
# ==========================================

def get_all_companies():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            company_id,
            company_name,
            email,
            address,
            created_at

        FROM Company

        ORDER BY company_id DESC
    """)

    companies = cursor.fetchall()

    connection.close()

    return companies


# ==========================================
# ADD NEW COMPANY
# ==========================================

def add_company(company_name, email, address):

    company_name = company_name.strip()
    email = email.strip().lower()
    address = address.strip()

    if not company_name:
        return False, "Company name is required."

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            INSERT INTO Company
            (company_name, email, address)

            VALUES (?, ?, ?)
        """, (
            company_name,
            email if email else None,
            address
        ))

        connection.commit()

        return True, "Company added successfully!"

    except sqlite3.IntegrityError:

        return False, "This company email already exists."

    finally:

        connection.close()


# ==========================================
# DELETE COMPANY
# ==========================================

def delete_company(company_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            DELETE FROM Company
            WHERE company_id = ?
        """, (company_id,))

        connection.commit()

        if cursor.rowcount > 0:

            return True, "Company deleted successfully!"

        return False, "Company not found."

    except sqlite3.IntegrityError:

        return False, (
            "Cannot delete this company because users "
            "are associated with it."
        )

    finally:

        connection.close()


# ==========================================
# RUN DATABASE INITIALIZATION
# ==========================================

if __name__ == "__main__":

    initialize_database()

    insert_default_roles()
