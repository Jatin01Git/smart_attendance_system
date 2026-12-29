import sqlite3
import os


# ------------------------
# Database Path
# ------------------------

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

DB_PATH = os.path.join(
    BASE_DIR,
    "database",
    "attendance.db"
)


# ------------------------
# Create Database
# ------------------------

def create_database():

    connection = sqlite3.connect(
        DB_PATH
    )

    cursor = connection.cursor()

    # -------------------
    # Students Table
    # -------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id TEXT PRIMARY KEY,
            student_name TEXT
        )
    """)

    # -------------------
    # Attendance Table
    # -------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT,
            date TEXT,
            time TEXT
        )
    """)

    connection.commit()

    connection.close()

    print(
        "Database Created Successfully!"
    )


# ------------------------
# Main
# ------------------------

if __name__ == "__main__":
    create_database()
