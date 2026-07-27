import customtkinter as ctk
from tkinter import messagebox
import sqlite3
from ui.dashboard import Dashboard

ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")


class LoginApp:

    def __init__(self):

        self.root = ctk.CTk()

        self.root.title("BHAGWANTI MEDICATES Billing System")

        self.root.geometry("500x420")

        self.root.resizable(False, False)

        title = ctk.CTkLabel(
            self.root,
            text="BHAGWANTI MEDICATES",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        subtitle = ctk.CTkLabel(
            self.root,
            text="Chemist & Druggist",
            font=("Arial", 16)
        )
        subtitle.pack()

        self.username = ctk.CTkEntry(
            self.root,
            width=250,
            placeholder_text="Username"
        )
        self.username.pack(pady=20)

        self.password = ctk.CTkEntry(
            self.root,
            width=250,
            show="*",
            placeholder_text="Password"
        )
        self.password.pack()

        login_btn = ctk.CTkButton(
            self.root,
            text="Login",
            width=200,
            command=self.login
        )

        login_btn.pack(pady=30)

        self.root.mainloop()

    def login(self):

        conn = sqlite3.connect("database/pharmacy.db")

        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (
                self.username.get(),
                self.password.get()
            )
        )

        user = cur.fetchone()

        conn.close()

        if user:

            self.root.destroy()

            Dashboard()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password"
            )


if __name__ == "__main__":

    LoginApp()