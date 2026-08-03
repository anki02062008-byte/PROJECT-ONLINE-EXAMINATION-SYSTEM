import tkinter as tk
from tkinter import messagebox

class RegisterView(tk.Frame):
    def __init__(self, parent, controller, on_register_success):
        super().__init__(parent)
        self.controller = controller
        self.on_register_success = on_register_success
        self.build_ui()

    def build_ui(self):
        tk.Label(self, text="Register New Account", font=("Arial", 20, "bold")).pack(pady=18)

        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Label(frame, text="Full Name:", font=("Arial", 12)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.fullname_entry = tk.Entry(frame, font=("Arial", 12))
        self.fullname_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame, text="Username:", font=("Arial", 12)).grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.username_entry = tk.Entry(frame, font=("Arial", 12))
        self.username_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame, text="Password:", font=("Arial", 12)).grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.password_entry = tk.Entry(frame, show="*", font=("Arial", 12))
        self.password_entry.grid(row=2, column=1, padx=5, pady=5)

        register_btn = tk.Button(self, text="Create Account", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                                 command=self.handle_register, width=18)
        register_btn.pack(pady=14)

        back_btn = tk.Button(self, text="Back to Login", font=("Arial", 11), bg="#757575", fg="white",
                             command=self.on_register_success, width=18)
        back_btn.pack(pady=4)

    def handle_register(self):
        full_name = self.fullname_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not full_name or not username or not password:
            messagebox.showwarning("Input Error", "Please complete all registration fields.")
            return

        if self.controller.register_user(username, password, full_name):
            messagebox.showinfo("Success", "Account created successfully. Please log in.")
            self.on_register_success()
        else:
            messagebox.showerror("Registration Failed", "Username already exists or registration failed.")
