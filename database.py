import sqlite3
import os

# Create database folder if it doesn't exist
os.makedirs("database", exist_ok=True)

DB_PATH = "database/pharmacy.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_tables():

    conn = get_connection()
    cur = conn.cursor()

    # ---------------- USERS ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)
    cur.execute("""
        INSERT OR IGNORE INTO users(username, password)
        VALUES('admin', 'admin123')
    """)

    # ---------------- MEDICINES ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS medicines(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        company TEXT,
        batch TEXT,
        expiry TEXT,
        purchase_price REAL,
        sale_price REAL,
        stock INTEGER,
        gst REAL,
        location TEXT
    )
    """)

    # ---------------- CUSTOMERS ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS customers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        mobile TEXT,
        address TEXT
    )
    """)

    # ---------------- PURCHASES ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS purchases(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        medicine_id INTEGER,
        quantity INTEGER,
        purchase_price REAL,
        supplier TEXT,
        date TEXT
    )
    """)

    # ---------------- SALES ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS sales(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_no TEXT,
        customer_name TEXT,
        total REAL,
        discount REAL,
        gst REAL,
        grand_total REAL,
        date TEXT
    )
    """)

    # ---------------- SALE ITEMS ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS sale_items(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_no TEXT,
        medicine_name TEXT,
        quantity INTEGER,
        rate REAL,
        amount REAL
    )
    """)

    conn.commit()
    conn.close()

    print("Database created successfully.")


if __name__ == "__main__":
    create_tables()