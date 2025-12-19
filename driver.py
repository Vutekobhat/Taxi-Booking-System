# driver.py - 100% WORKING + TEAL BUTTONS
import tkinter as tk
from tkinter import messagebox, simpledialog

BG = "#EAE0C8"
FG = "#708090"
BTN = "#708090"
ENTRY = "#DAD0BC"
ACCENT = "#DAD0BC"
TEAL = "#008080"


class DriverUI:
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

        tk.Label(self.root, text=f"Welcome, {self.user[1]} (Driver)", font=("Georgia", 24, "bold"),
                 bg=BG, fg=BTN).pack(pady=20)

        top = tk.Frame(self.root, bg=BG)
        top.pack(pady=10)
        tk.Button(top, text="Logout", command=self.logout,
                  bg=BTN, fg=TEAL).pack(side="left", padx=8)
        tk.Button(top, text="Back", command=self.logout_callback,
                  bg=ACCENT, fg=TEAL).pack(side="left", padx=8)
        tk.Button(top, text="Profile", command=self.open_profile,
                  bg=BTN, fg=TEAL, font=("Arial", 10, "bold")).pack(side="left", padx=8)

        list_frame = tk.LabelFrame(self.root, text=" Assigned Rides ", bg=BG, fg=FG,
                                   font=("Arial", 14, "bold"), padx=20, pady=20)
        list_frame.pack(padx=20, pady=15, fill="both", expand=True)

        self.rides_list = tk.Listbox(list_frame, font=(
            "Courier", 10), bg=ENTRY, fg=FG, height=15)
        self.rides_list.pack(fill="both", expand=True, padx=10, pady=10)
        self.rides_list.bind("<<ListboxSelect>>",
                             lambda e: self.update_buttons())

        actions = tk.Frame(self.root, bg=BG)
        actions.pack(pady=10)

        self.accept_btn = tk.Button(actions, text="Accept Ride", command=self.accept_ride,
                                    bg="#4CAF50", fg=TEAL, font=("Arial", 11, "bold"), state="disabled")
        self.accept_btn.pack(side="left", padx=10)

        self.decline_btn = tk.Button(actions, text="Decline Ride", command=self.decline_ride,
                                     bg="#f44336", fg=TEAL, font=("Arial", 11, "bold"), state="disabled")
        self.decline_btn.pack(side="left", padx=10)

        self.start_btn = tk.Button(actions, text="Start Ride", command=self.start_ride,
                                   bg="#FF9800", fg=TEAL, font=("Arial", 11, "bold"), state="disabled")
        self.start_btn.pack(side="left", padx=10)

        self.end_btn = tk.Button(actions, text="End Ride", command=self.end_ride,
                                 bg="#9C27B0", fg=TEAL, font=("Arial", 11, "bold"), state="disabled")
        self.end_btn.pack(side="left", padx=10)

        self.refresh_rides()

    def refresh_rides(self):
        self.rides_list.delete(0, tk.END)
        rides = self.db.get_driver_rides(self.user[0])
        for ride in rides:
            ride_id, customer_name, pickup, dropoff, status = ride
            self.rides_list.insert(
                tk.END, f"{ride_id} | {customer_name} | {pickup} to {dropoff} | {status}")
        self.update_buttons()

    def update_buttons(self):
        sel = self.rides_list.curselection()
        if not sel:
            for btn in [self.accept_btn, self.decline_btn, self.start_btn, self.end_btn]:
                btn.config(state="disabled")
            return
        ride_id = int(self.rides_list.get(sel[0]).split("|")[0].strip())
        status = self.rides_list.get(sel[0]).split("|")[-1].strip()
        self.accept_btn.config(state="normal" if status ==
                               "Assigned" else "disabled")
        self.decline_btn.config(
            state="normal" if status == "Assigned" else "disabled")
        self.start_btn.config(state="normal" if status ==
                              "Accepted" else "disabled")
        self.end_btn.config(state="normal" if status ==
                            "Started" else "disabled")

    def accept_ride(self):
        sel = self.rides_list.curselection()
        ride_id = int(self.rides_list.get(sel[0]).split("|")[0].strip())
        self.db.accept_ride(ride_id)
        messagebox.showinfo("Success", "Ride accepted!")
        self.refresh_rides()

    def decline_ride(self):
        sel = self.rides_list.curselection()
        ride_id = int(self.rides_list.get(sel[0]).split("|")[0].strip())
        self.db.decline_ride(ride_id)
        messagebox.showinfo("Declined", "Ride declined")
        self.refresh_rides()

    def start_ride(self):
        sel = self.rides_list.curselection()
        ride_id = int(self.rides_list.get(sel[0]).split("|")[0].strip())
        self.db.start_ride(ride_id)
        messagebox.showinfo("Started", "Ride started!")
        self.refresh_rides()

    def end_ride(self):
        sel = self.rides_list.curselection()
        ride_id = int(self.rides_list.get(sel[0]).split("|")[0].strip())
        amount = simpledialog.askfloat("Payment", "Enter fare amount:")
        if amount:
            method = simpledialog.askstring(
                "Payment", "Payment method (Cash/Card):")
            self.db.end_ride(ride_id, method or "Cash", amount)
            messagebox.showinfo(
                "Completed", "Ride completed & payment recorded!")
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
