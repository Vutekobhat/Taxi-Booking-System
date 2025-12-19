# database.py
import sqlite3


class Database:
    def __init__(self, db_name="taxi_app.db"):
        self.db_name = db_name
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        c = self.conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT,
                phone TEXT,
                email TEXT,
                username TEXT UNIQUE,
                password TEXT,
                user_type TEXT
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS rides (
                id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                driver_id INTEGER,
                status TEXT,
                pickup TEXT,
                dropoff TEXT,
                FOREIGN KEY(customer_id) REFERENCES users(id),
                FOREIGN KEY(driver_id) REFERENCES users(id)
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY,
                ride_id INTEGER,
                amount REAL,
                method TEXT,
                FOREIGN KEY(ride_id) REFERENCES rides(id)
            )
        ''')
        self.conn.commit()

    def get_next_id(self, table):
        c = self.conn.cursor()
        c.execute(f"SELECT MAX(id) FROM {table}")
        max_id = c.fetchone()[0]
        if table == 'users':
            return max(1000, max_id or 1000) + 1
        if table == 'rides':
            return max(4000, max_id or 4000) + 1
        if table == 'payments':
            return max(5000, max_id or 5000) + 1
        return (max_id or 0) + 1

    def register_user(self, name, phone, email, username, password, user_type):
        try:
            user_id = self.get_next_id('users')
            c = self.conn.cursor()
            c.execute("INSERT INTO users (id, name, phone, email, username, password, user_type) VALUES (?, ?, ?, ?, ?, ?, ?)",
                      (user_id, name, phone, email, username, password, user_type))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def authenticate_user(self, username, password):
        c = self.conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?",
                  (username, password))
        return c.fetchone()

    def get_users_by_type(self, user_type):
        c = self.conn.cursor()
        c.execute("SELECT * FROM users WHERE user_type=?", (user_type,))
        return c.fetchall()

    def request_ride(self, customer_id, pickup, dropoff):
        ride_id = self.get_next_id('rides')
        c = self.conn.cursor()
        c.execute("INSERT INTO rides (id, customer_id, driver_id, status, pickup, dropoff) VALUES (?, ?, ?, ?, ?, ?)",
                  (ride_id, customer_id, None, "Pending", pickup, dropoff))
        self.conn.commit()

    def cancel_ride(self, ride_id):
        c = self.conn.cursor()
        c.execute("DELETE FROM rides WHERE id=? AND status='Pending'", (ride_id,))
        self.conn.commit()

    def get_customer_rides(self, customer_id):
        c = self.conn.cursor()
        c.execute("""
            SELECT rides.id, rides.pickup, rides.dropoff, rides.status, users.name AS driver_name
            FROM rides LEFT JOIN users ON rides.driver_id = users.id
            WHERE rides.customer_id=? ORDER BY rides.id ASC
        """, (customer_id,))
        return c.fetchall()

    def get_driver_rides(self, driver_id):
        c = self.conn.cursor()
        c.execute("""
            SELECT rides.id, cu.name, rides.pickup, rides.dropoff, rides.status
            FROM rides JOIN users cu ON rides.customer_id = cu.id
            WHERE rides.driver_id = ? ORDER BY rides.id ASC
        """, (driver_id,))
        return c.fetchall()

    def get_all_rides(self):
        c = self.conn.cursor()
        c.execute("""
            SELECT rides.id, cu.name AS customer, dr.name AS driver, rides.pickup, rides.dropoff, rides.status
            FROM rides
            LEFT JOIN users cu ON rides.customer_id = cu.id
            LEFT JOIN users dr ON rides.driver_id = dr.id
            ORDER BY rides.id ASC
        """)
        return c.fetchall()

    def get_all_payments(self):
        c = self.conn.cursor()
        c.execute("""
            SELECT p.id, p.ride_id, cu.name, dr.name, p.amount, p.method, r.status
            FROM payments p
            JOIN rides r ON p.ride_id = r.id
            JOIN users cu ON r.customer_id = cu.id
            LEFT JOIN users dr ON r.driver_id = dr.id
        """)
        return c.fetchall()

    def assign_driver(self, ride_id, driver_id):
        c = self.conn.cursor()
        c.execute(
            "UPDATE rides SET driver_id=?, status='Assigned' WHERE id=?", (driver_id, ride_id))
        self.conn.commit()

    def accept_ride(self, ride_id):
        c = self.conn.cursor()
        c.execute("UPDATE rides SET status='Accepted' WHERE id=?", (ride_id,))
        self.conn.commit()

    def decline_ride(self, ride_id):
        c = self.conn.cursor()
        c.execute(
            "UPDATE rides SET status='Declined', driver_id=NULL WHERE id=?", (ride_id,))
        self.conn.commit()

    def start_ride(self, ride_id):
        c = self.conn.cursor()
        c.execute("UPDATE rides SET status='Started' WHERE id=?", (ride_id,))
        self.conn.commit()

    def end_ride(self, ride_id, payment_method, amount):
        c = self.conn.cursor()
        c.execute("UPDATE rides SET status='Completed' WHERE id=?", (ride_id,))
        payment_id = self.get_next_id('payments')
        c.execute("INSERT INTO payments (id, ride_id, amount, method) VALUES (?, ?, ?, ?)",
                  (payment_id, ride_id, amount, payment_method))
        self.conn.commit()

    # NEW: Profile Update Method
    def update_user_profile(self, user_id, name, phone, email, new_password=None):
        try:
            c = self.conn.cursor()
            if new_password:
                c.execute("UPDATE users SET name=?, phone=?, email=?, password=? WHERE id=?",
                          (name, phone, email, new_password, user_id))
            else:
                c.execute("UPDATE users SET name=?, phone=?, email=? WHERE id=?",
                          (name, phone, email, user_id))
            self.conn.commit()
            return True
        except:
            return False
