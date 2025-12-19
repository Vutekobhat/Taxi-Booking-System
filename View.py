# View.py - Improved version
import sqlite3
import os

DB_NAME = "taxi_app.db"

if not os.path.exists(DB_NAME):
    print(f"Database '{DB_NAME}' not found!")
    print("Please run 'python main.py' first to create the database.")
    exit()

conn = sqlite3.connect(DB_NAME)
c = conn.cursor()

try:
    print("\n===== USERS TABLE =====\n")
    c.execute("SELECT * FROM users")
    for row in c.fetchall():
        print(row)
    if c.rowcount == 0:
        print("(empty)")

    print("\n===== RIDES TABLE =====\n")
    c.execute("SELECT * FROM rides")
    for row in c.fetchall():
        print(row)
    if c.rowcount == 0:
        print("(empty)")

    print("\n===== PAYMENTS TABLE =====\n")
    c.execute("SELECT * FROM payments")
    for row in c.fetchall():
        print(row)

except sqlite3.OperationalError as e:
    print(f"Error: {e}")
    print("Run 'python main.py' at least once to create the database tables.")

conn.close()
