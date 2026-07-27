from ui.medicines import MedicinesWindow
import customtkinter as ctk

ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")


class Dashboard:

    def __init__(self):

        self.root = ctk.CTk()
        self.root.title("BHAGWANTI MEDICATES")
        self.root.geometry("1200x700")
        self.root.state("zoomed")

        # ==========================
        # Header
        # ==========================

        header = ctk.CTkFrame(self.root, height=70, corner_radius=0)
        header.pack(fill="x")

        title = ctk.CTkLabel(
            header,
            text="BHAGWANTI MEDICATES",
            font=("Arial", 28, "bold")
        )
        title.pack(side="left", padx=20, pady=15)

        admin = ctk.CTkLabel(
            header,
            text="Administrator",
            font=("Arial", 16)
        )
        admin.pack(side="right", padx=20)

        # ==========================
        # Main Area
        # ==========================

        main = ctk.CTkFrame(self.root)
        main.pack(fill="both", expand=True)

        # ==========================
        # Sidebar
        # ==========================

        sidebar = ctk.CTkFrame(main, width=220)
        sidebar.pack(side="left", fill="y")

        buttons = [
            "🏠 Dashboard",
            "💊 Medicines",
            "🧾 Billing",
            "📦 Purchase",
            "📊 Reports",
            "💾 Backup",
            "⚙ Settings"
        ]

        for text in buttons:

            if text == "💊 Medicines":

                btn = ctk.CTkButton(
                    sidebar,
                    text=text,
                    width=180,
                    height=45,
                    command=self.open_medicines
                )

            else:

                btn = ctk.CTkButton(
                    sidebar,
                    text=text,
                    width=180,
                    height=45
                )

            btn.pack(pady=8, padx=20)

        # ==========================
        # Content Area
        # ==========================

        self.content = ctk.CTkFrame(main)
        self.content.pack(side="left", fill="both", expand=True)

        welcome = ctk.CTkLabel(
            self.content,
            text="Welcome to BHAGWANTI MEDICATES",
            font=("Arial", 30, "bold")
        )
        welcome.pack(pady=50)

        self.root.mainloop()

    # ==========================
    # Medicines Window
    # ==========================

    def open_medicines(self):
        MedicinesWindow()


if __name__ == "__main__":
    Dashboard()