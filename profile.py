# profile.py
import tkinter as tk
from tkinter import messagebox

BG = "#EAE0C8"
FG = "#708090"
BTN = "#708090"
ENTRY = "#DAD0BC"
TEAL = "#008080"   # ← Added Teal


class ProfileUI:
    def __init__(self, root, db, user, back_callback):
        self.root = root
        self.db = db
        self.user = user
        self.back_callback = back_callback
        self.build_ui()

    def build_ui(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.root.configure(bg=BG)
        self.root.title("My Profile")
        self.root.geometry("620x720")

        tk.Label(self.root, text="My Profile", font=(
            "Georgia", 32, "bold"), bg=BG, fg=BTN).pack(pady=35)

        frame = tk.LabelFrame(self.root, text=" Update Details ", font=("Arial", 14, "bold"),
                              bg=BG, fg=FG, padx=30, pady=30)
        frame.pack(padx=30, pady=20, fill="both", expand=True)

        labels = ["Name", "Phone", "Email", "Username"]
        values = [self.user[1], self.user[2], self.user[3], self.user[4]]
        self.entries = {}

        for i, (label, value) in enumerate(zip(labels, values)):
            tk.Label(frame, text=f"{label}:", font=("Arial", 13, "bold"), bg=BG, fg=FG).grid(
                row=i, column=0, sticky="w", pady=15, padx=10)
            entry = tk.Entry(frame, width=38, font=(
                "Arial", 12), bg=ENTRY, relief="sunken", bd=3)
            entry.insert(0, value)
            if label == "Username":
                entry.config(
                    state="readonly", disabledbackground="#f0f0f0", disabledforeground="gray")
            entry.grid(row=i, column=1, pady=15, padx=10)
            self.entries[label] = entry

        tk.Label(frame, text="New Password:", font=("Arial", 13, "bold"),
                 bg=BG, fg=FG).grid(row=4, column=0, sticky="w", pady=15, padx=10)
        self.new_pass = tk.Entry(frame, width=38, font=(
            "Arial", 12), show="*", bg=ENTRY, relief="sunken", bd=3)
        self.new_pass.grid(row=4, column=1, pady=15, padx=10)

        tk.Label(frame, text="Confirm Password:", font=("Arial", 13, "bold"),
                 bg=BG, fg=FG).grid(row=5, column=0, sticky="w", pady=15, padx=10)
        self.confirm_pass = tk.Entry(frame, width=38, font=(
            "Arial", 12), show="*", bg=ENTRY, relief="sunken", bd=3)
        self.confirm_pass.grid(row=5, column=1, pady=15, padx=10)

        btn_frame = tk.Frame(self.root, bg=BG)
        btn_frame.pack(pady=40)

        tk.Button(btn_frame, text="SAVE CHANGES", command=self.save_changes,
                  bg="#4CAF50", fg=TEAL, font=("Arial", 14, "bold"), width=18, height=2,
                  relief="raised", bd=5).pack(side="left", padx=25)
        tk.Button(btn_frame, text="BACK", command=self.back_callback,
                  bg="#f44336", fg=TEAL, font=("Arial", 14, "bold"), width=12, height=2,
                  relief="raised", bd=5).pack(side="left", padx=25)

    def save_changes(self):
        name = self.entries["Name"].get().strip()
        phone = self.entries["Phone"].get().strip()
        email = self.entries["Email"].get().strip()
        new_pwd = self.new_pass.get()
        confirm_pwd = self.confirm_pass.get()

        if not all([name, phone, email]):
            messagebox.showerror("Error", "Name, Phone and Email required!")
            return
        if new_pwd and (new_pwd != confirm_pwd or len(new_pwd) < 4):
            messagebox.showerror(
                "Error", "Passwords must match and be 4+ characters!")
            return

        success = self.db.update_user_profile(
            self.user[0], name, phone, email, new_pwd or None)
        if success:
            messagebox.showinfo("Success", "Profile updated!")
            self.back_callback()
        else:
            messagebox.showerror("Error", "Update failed.")
