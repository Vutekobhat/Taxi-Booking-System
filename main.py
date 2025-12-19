# main.py – FINAL PERFECT VERSION (Correct size, working Back button, everything fixed)
import tkinter as tk
from tkinter import messagebox
from database import Database
from customer import CustomerUI
from driver import DriverUI
from admin import AdminUI

# Your gorgeous color palette
BG = "#EAE0C8"         # Pearl background
FG = "#708090"         # Slate gray text
BTN_COLOR = "#DAD0BC"  # Bone buttons
TEAL = "#008080"       # Teal text


class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Taxi Booking System")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)   # Nice fixed size
        self.db = Database()
        self.current_user = None
        self.show_login()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_window()
        self.root.geometry("700x700")        # Perfect size for login

        tk.Label(self.root, text="Taxi Booking System",
                 font=("Georgia", 40, "bold"), bg=BG, fg=FG).pack(pady=90)

        # Form frame
        form = tk.Frame(self.root, bg=BG)
        form.pack(pady=30)

        # Username
        tk.Label(form, text="Username:", font=("Arial", 18, "bold"), bg=BG, fg=FG)\
            .grid(row=0, column=0, pady=20, padx=20, sticky="e")
        username_entry = tk.Entry(form, font=("Arial", 16), width=30,
                                  bg="white", relief="solid", bd=2)
        username_entry.grid(row=0, column=1, pady=20, padx=20)

        # Password
        tk.Label(form, text="Password:", font=("Arial", 18, "bold"), bg=BG, fg=FG)\
            .grid(row=1, column=0, pady=20, padx=20, sticky="e")
        password_entry = tk.Entry(form, font=("Arial", 16), width=30,
                                  show="*", bg="white", relief="solid", bd=2)
        password_entry.grid(row=1, column=1, pady=20, padx=20)

        def login():
            user = self.db.authenticate_user(username_entry.get().strip(),
                                             password_entry.get())
            if not user:
                messagebox.showerror(
                    "Login Failed", "Invalid username or password")
                return
            self.current_user = user
            self.open_dashboard()

        # Buttons
        btn_frame = tk.Frame(self.root, bg=BG)
        btn_frame.pack(pady=50)

        tk.Button(btn_frame, text="LOGIN", command=login,
                  bg=BTN_COLOR, fg=TEAL, font=("Arial", 16, "bold"),
                  width=18, height=2, relief="raised", bd=4).pack(pady=12)

        tk.Button(btn_frame, text="Register New Account", command=self.show_register,
                  bg=BTN_COLOR, fg=TEAL, font=("Arial", 15),
                  width=30, height=2, relief="raised", bd=4).pack(pady=8)

    def show_register(self):
        self.clear_window()
        # Slightly larger for register form
        self.root.geometry("760x900")

        # Header
        tk.Label(self.root, text="Create Account",
                 font=("Georgia", 38, "bold"), bg=BG, fg=FG).pack(pady=40)

        # Back Button (Top Right)
        top_bar = tk.Frame(self.root, bg=BG)
        top_bar.pack(fill="x", pady=(0, 15))
        tk.Button(top_bar, text="Back", command=self.show_login,
                  bg=BTN_COLOR, fg=TEAL, font=("Arial", 12, "bold"),
                  width=10, relief="raised", bd=3).pack(side="right", padx=40)

        # Form
        form = tk.Frame(self.root, bg=BG)
        form.pack(pady=20)

        fields = ["Name", "Phone", "Email", "Username", "Password"]
        self.reg_entries = {}

        for i, field in enumerate(fields):
            tk.Label(form, text=f"{field}:", font=("Arial", 16, "bold"),
                     bg=BG, fg=FG).grid(row=i, column=0, pady=18, padx=40, sticky="w")
            ent = tk.Entry(form, font=("Arial", 15), width=34,
                           bg="white", relief="solid", bd=2)
            if field == "Password":
                ent.config(show="*")
            ent.grid(row=i, column=1, pady=18, padx=40)
            self.reg_entries[field] = ent

        # User Type
        tk.Label(form, text="User Type:", font=("Arial", 16, "bold"),
                 bg=BG, fg=FG).grid(row=5, column=0, pady=18, padx=40, sticky="w")
        self.user_type_var = tk.StringVar(value="Customer")
        dropdown = tk.OptionMenu(
            form, self.user_type_var, "Customer", "Driver", "Admin")
        dropdown.config(font=("Arial", 15), bg="white", width=31)
        dropdown.grid(row=5, column=1, pady=18, padx=40)

        def register():
            data = {k: v.get().strip() for k, v in self.reg_entries.items()}
            if not all(data.values()):
                messagebox.showerror("Error", "All fields are required!")
                return
            if len(data["Password"]) < 4:
                messagebox.showerror(
                    "Error", "Password must be at least 4 characters")
                return

            success = self.db.register_user(
                data["Name"], data["Phone"], data["Email"],
                data["Username"], data["Password"],
                self.user_type_var.get().lower()
            )
            if success:
                messagebox.showinfo("Success", "Account created successfully!")
                self.show_login()
            else:
                messagebox.showerror("Error", "Username already taken!")

        # Register Button
        tk.Button(self.root, text="REGISTER", command=register,
                  bg=BTN_COLOR, fg=TEAL, font=("Arial", 18, "bold"),
                  width=28, height=2, relief="raised", bd=5).pack(pady=50)

    def open_dashboard(self):
        self.clear_window()
        user_type = self.current_user[6].lower()
        if user_type == "customer":
            CustomerUI(self.root, self.db, self.current_user, self.show_login)
        elif user_type == "driver":
            DriverUI(self.root, self.db, self.current_user, self.show_login)
        elif user_type == "admin":
            AdminUI(self.root, self.db, self.current_user, self.show_login)


# FIXED: Only one tk.Tk()!
if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()
