import sqlite3

DB_NAME = "taxi_app.db"

conn = sqlite3.connect(DB_NAME)
c = conn.cursor()

confirm = input("Are you sure you want to DELETE ALL DATA? (yes/no): ")

if confirm.lower() == "yes":
    c.execute("DELETE FROM users;")
    c.execute("DELETE FROM rides;")
    conn.commit()
    print("All data deleted successfully.")
else:
    print("Cancelled. No data deleted.")

conn.close()
