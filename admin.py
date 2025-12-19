# admin.py - 100% WORKING + TEAL BUTTONS
import tkinter as tk
from tkinter import messagebox, simpledialog

TEAL = "#008080"


class AdminUI:
    def __init__(self, root, db, user, logout_callback):
        self.root = root
        self.db = db
        self.user = user
        self.logout_callback = logout_callback
        self.assign_button = None
        self.build_ui()

    def build_ui(self):
        self.root.configure(bg="#EAE0C8")
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text=f"Admin: {self.user[1]}", font=("Georgia", 34, "bold"),
                 bg="#EAE0C8", fg="#708090").pack(pady=40)

        top = tk.Frame(self.root, bg="#EAE0C8")
        top.pack(pady=20)

        tk.Button(top, text="Logout", command=self.logout,
                  bg="#f44336", fg=TEAL, font=("Arial", 12, "bold"), width=12).pack(side="left", padx=15)
        tk.Button(top, text="Back", command=self.logout_callback,
                  bg="#DAD0BC", fg=TEAL, font=("Arial", 12, "bold"), width=10).pack(side="left", padx=15)
        tk.Button(top, text="Profile", command=self.open_profile,
                  bg="#708090", fg=TEAL, font=("Arial", 12, "bold"), width=12).pack(side="left", padx=15)

        options = tk.Frame(self.root, bg="#EAE0C8")
        options.pack(pady=40)

        btn_style = {"bg": "#708090", "fg": TEAL, "font": (
            "Arial", 14, "bold"), "width": 20, "height": 2, "relief": "raised"}
        tk.Button(options, text="View Customers", command=self.view_customers,
                  **btn_style).grid(row=0, column=0, padx=20, pady=15)
        tk.Button(options, text="View Drivers", command=self.view_drivers,
                  **btn_style).grid(row=0, column=1, padx=20, pady=15)
        tk.Button(options, text="All Rides", command=self.view_rides,
                  **btn_style).grid(row=1, column=0, padx=20, pady=15)
        tk.Button(options, text="Payments", command=self.view_payments,
                  **btn_style).grid(row=1, column=1, padx=20, pady=15)

        self.listbox = tk.Listbox(self.root, font=(
            "Courier", 11), bg="#DAD0BC", fg="#708090", height=18)
        self.listbox.pack(padx=40, pady=20, fill="both", expand=True)

    def view_customers(self):
        self.listbox.delete(0, tk.END)
        for u in self.db.get_users_by_type("customer"):
            self.listbox.insert(tk.END, f"{u[0]} | {u[1]} | {u[2]} | {u[3]}")

    def view_drivers(self):
        self.listbox.delete(0, tk.END)
        for u in self.db.get_users_by_type("driver"):
            self.listbox.insert(tk.END, f"{u[0]} | {u[1]} | {u[2]} | {u[3]}")

    def view_rides(self):
        self.listbox.delete(0, tk.END)
        for r in self.db.get_all_rides():
            driver = r[2] if r[2] else "Not Assigned"
            self.listbox.insert(
                tk.END, f"{r[0]} | Customer: {r[1]} | Driver: {driver} | {r[3]} to {r[4]} | {r[5]}")
        if self.assign_button:
            self.assign_button.destroy()
        self.assign_button = tk.Button(self.root, text="Assign Driver", command=self.assign_driver,
                                       bg="#4CAF50", fg=TEAL, font=("Arial", 12, "bold"))
        self.assign_button.pack(pady=10)

    def assign_driver(self):
        sel = self.listbox.curselection()
        if not sel:
            messagebox.showerror("Error", "Select a ride")
            return
        ride_id = int(self.listbox.get(sel[0]).split("|")[0].strip())
        driver_id = simpledialog.askinteger("Assign", "Enter Driver ID:")
        if driver_id:
            self.db.assign_driver(ride_id, driver_id)
            messagebox.showinfo("Success", "Driver assigned!")
            self.view_rides()

    def view_payments(self):
        self.listbox.delete(0, tk.END)
        for p in self.db.get_all_payments():
            self.listbox.insert(
                tk.END, f"Payment {p[0]} | Ride {p[1]} | Customer: {p[2]} | Amount: ${p[4]} | {p[5]}")

    def logout(self):
        self.logout_callback()

    def open_profile(self):
        from profile import ProfileUI
        ProfileUI(self.root, self.db, self.user, self.back_to_dashboard)

    def back_to_dashboard(self):
        refreshed = self.db.authenticate_user(self.user[4], self.user[5])
        if refreshed:
            self.user = refreshed
        self.build_ui()
