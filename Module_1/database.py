import sqlite3


DB_NAME = "users.db"
USERS_FILE = "users.txt"


# ============================================================
# CREATE DATABASE
# ============================================================

def create_database():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()

    conn.close()

    # Create/update users.txt
    sync_users_to_file()


# ============================================================
# SYNC ALL USERS TO TEXT FILE
# ============================================================

def sync_users_to_file():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT username, password
        FROM users
        ORDER BY id
    """)

    users = cursor.fetchall()

    conn.close()

    # Rewrite the complete users.txt file
    # This prevents duplicate users.

    with open(
        USERS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        for username, password in users:

            file.write(
                f"Username: {username}\n"
            )

            file.write(
                f"Password: {password}\n"
            )

            file.write(
                "-" * 40 + "\n"
            )


# ============================================================
# REGISTER USER
# ============================================================

def register_user(username, password):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO users (username, password)
            VALUES (?, ?)
            """,
            (username, password)
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()

        # Update users.txt after database connection closes
        sync_users_to_file()


# ============================================================
# CHECK LOGIN
# ============================================================

def check_login(username, password):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE username = ? AND password = ?
        """,
        (username, password)
    )

    user = cursor.fetchone()

    conn.close()

    return user