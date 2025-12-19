# customer.py - 100% WORKING + TEAL BUTTONS
import tkinter as tk
from tkinter import messagebox

BG = "#EAE0C8"
FG = "#708090"
BTN = "#708090"
ENTRY = "#DAD0BC"
ACCENT = "#DAD0BC"
TEAL = "#008080"   # Beautiful teal text


class CustomerUI:
    def __init__(self, root, db, user, logout_callback):
        self.root = root
        self.db = db
        self.user = user
        self.logout_callback = logout_callback
        self.build_ui()

    def build_ui(self):
        self.root.configure(bg=BG)
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text=f"Welcome, {self.user[1]}", font=("Georgia", 24, "bold"),
                 bg=BG, fg=BTN).pack(pady=20)

        top_btn = tk.Frame(self.root, bg=BG)
        top_btn.pack(pady=10)
        tk.Button(top_btn, text="Logout", command=self.logout, bg=BTN, fg=TEAL,
                  font=("Arial", 10, "bold")).pack(side="left", padx=8)
        tk.Button(top_btn, text="Back", command=self.logout_callback, bg=ACCENT, fg=TEAL,
                  font=("Arial", 10)).pack(side="left", padx=8)
        tk.Button(top_btn, text="Profile", command=self.open_profile,
                  bg=BTN, fg=TEAL, font=("Arial", 10, "bold")).pack(side="left", padx=8)

        # Request Ride Section
        req_frame = tk.LabelFrame(self.root, text=" Request New Ride ", bg=BG, fg=FG,
                                  font=("Arial", 14, "bold"), padx=20, pady=20)
        req_frame.pack(padx=20, pady=15, fill="x")

        tk.Label(req_frame, text="Pickup:", bg=BG, fg=FG, font=(
            "Arial", 12)).grid(row=0, column=0, sticky="w", pady=8)
        self.pickup_entry = tk.Entry(
            req_frame, width=40, font=("Arial", 11), bg=ENTRY)
        self.pickup_entry.grid(row=0, column=1, padx=10, pady=8)

        tk.Label(req_frame, text="Dropoff:", bg=BG, fg=FG, font=(
            "Arial", 12)).grid(row=1, column=0, sticky="w", pady=8)
        self.dropoff_entry = tk.Entry(
            req_frame, width=40, font=("Arial", 11), bg=ENTRY)
        self.dropoff_entry.grid(row=1, column=1, padx=10, pady=8)

        btns = tk.Frame(req_frame, bg=BG)
        btns.grid(row=2, column=0, columnspan=2, pady=15)
        tk.Button(btns, text="Request Ride", command=self.request_ride,
                  bg=BTN, fg=TEAL, font=("Arial", 11, "bold")).pack(side="left", padx=10)
        tk.Button(btns, text="Cancel Selected", command=self.cancel_ride,
                  bg="#f44336", fg=TEAL, font=("Arial", 11)).pack(side="left", padx=10)

        # Rides List
        list_frame = tk.LabelFrame(self.root, text=" Your Rides ", bg=BG, fg=FG,
                                   font=("Arial", 14, "bold"), padx=15, pady=15)
        list_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.rides_list = tk.Listbox(list_frame, font=("Courier", 10), bg=ENTRY, fg=FG,
                                     height=12, relief="flat")
        self.rides_list.pack(fill="both", expand=True, padx=10, pady=10)
        self.refresh_rides()

    def refresh_rides(self):
        self.rides_list.delete(0, tk.END)
        rides = self.db.get_customer_rides(self.user[0])
        for ride in rides:
            ride_id, pickup, dropoff, status, driver_name = ride
            driver = driver_name if driver_name else "Not Assigned"
            self.rides_list.insert(tk.END,
                                   f"{ride_id} | {pickup} to {dropoff} | Status: {status} | Driver: {driver}")

    def request_ride(self):
        pickup = self.pickup_entry.get().strip()
        dropoff = self.dropoff_entry.get().strip()
        if not pickup or not dropoff:
            messagebox.showerror("Error", "Please fill both locations")
            return
        self.db.request_ride(self.user[0], pickup, dropoff)
        messagebox.showinfo("Success", "Ride requested successfully!")
        self.pickup_entry.delete(0, tk.END)
        self.dropoff_entry.delete(0, tk.END)
        self.refresh_rides()

    def cancel_ride(self):
        sel = self.rides_list.curselection()
        if not sel:
            messagebox.showerror("Error", "Select a ride to cancel")
            return
        ride_id = int(self.rides_list.get(sel[0]).split('|')[0].strip())
        self.db.cancel_ride(ride_id)
        messagebox.showinfo("Success", "Ride cancelled")
        self.refresh_rides()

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
