import customtkinter as ctk
import sqlite3
from tkinter import ttk, messagebox


class MedicinesWindow:

    def __init__(self):
        self.win = ctk.CTkToplevel()
        self.win.title("Medicine Master")
        self.win.geometry("1200x700")

        title = ctk.CTkLabel(
            self.win,
            text="Medicine Master",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=10)

        form = ctk.CTkFrame(self.win)
        form.pack(fill="x", padx=20, pady=10)

        fields = [
            "Medicine Name",
            "Company",
            "Batch",
            "Expiry",
            "Purchase Price",
            "Sale Price",
            "GST %",
            "Stock",
            "Location"
        ]

        self.entries = {}

        for i, field in enumerate(fields):
            lbl = ctk.CTkLabel(form, text=field)
            lbl.grid(row=i, column=0, padx=10, pady=5, sticky="w")

            ent = ctk.CTkEntry(form, width=250)
            ent.grid(row=i, column=1, padx=10, pady=5)

            self.entries[field] = ent