import tkinter as tk
from tkinter import messagebox
from typing import Any, Callable

class LoginView(tk.Frame):
    def __init__(
        self,
        parent: tk.Misc,
        controller: Any,
        on_login_success: Callable[[], None],
        on_register: Callable[[], None],
    ) -> None:
        super().__init__(parent)
        self.controller = controller
        self.on_login_success = on_login_success
        self.on_register = on_register
        self.build_ui()

    def build_ui(self):
        tk.Label(self, text="Online Examination System", font=("Arial", 20, "bold")).pack(pady=18)

        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Label(frame, text="Username:", font=("Arial", 12)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.username_entry = tk.Entry(frame, font=("Arial", 12))
        self.username_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame, text="Password:", font=("Arial", 12)).grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.password_entry = tk.Entry(frame, show="*", font=("Arial", 12))
        self.password_entry.grid(row=1, column=1, padx=5, pady=5)

        login_btn = tk.Button(self, text="Login", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                              command=self.handle_login, width=18)
        login_btn.pack(pady=12)

        register_btn = tk.Button(self, text="Register New Account", font=("Arial", 11), bg="#1976D2", fg="white",
                                 command=self.on_register, width=18)
        register_btn.pack(pady=4)

    def handle_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Input Error", "Please enter username and password.")
            return

        if self.controller.login(username, password):
            messagebox.showinfo("Login Success", f"Welcome back, {self.controller.current_user.full_name}!")
            self.on_login_success()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")
