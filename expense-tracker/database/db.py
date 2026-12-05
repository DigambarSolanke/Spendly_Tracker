import sqlite3
import os
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "spendly.db")


def get_db():
    """Return a SQLite connection with Row factory and foreign keys enabled."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create tables if they don't exist. Safe to call repeatedly."""
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
    """)
    conn.commit()
    conn.close()


def seed_db():
    """Insert demo data once. Skips if users table already has rows."""
    conn = get_db()

    row = conn.execute("SELECT COUNT(*) FROM users").fetchone()
    if row[0] > 0:
        conn.close()
        return

    password_hash = generate_password_hash("demo123")

    cursor = conn.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@spendly.com", password_hash),
    )
    user_id = cursor.lastrowid

    import datetime

    today = datetime.date.today()
    year, month = today.year, today.month

    expenses = [
        (user_id, 350.00, "Food",       f"{year}-{month:02d}-05", "Groceries at BigBasket"),
        (user_id, 120.00, "Transport",  f"{year}-{month:02d}-07", "Metro card recharge"),
        (user_id, 1500.00, "Bills",     f"{year}-{month:02d}-08", "Electricity bill"),
        (user_id, 500.00,  "Health",    f"{year}-{month:02d}-10", "Doctor consultation"),
        (user_id, 299.00,  "Entertainment", f"{year}-{month:02d}-12", "Netflix + Spotify"),
        (user_id, 2400.00, "Shopping",  f"{year}-{month:02d}-14", "New running shoes"),
        (user_id, 75.00,   "Other",     f"{year}-{month:02d}-16", "Stationery"),
        (user_id, 450.00,  "Food",      f"{year}-{month:02d}-18", "Dinner at Rooftop Cafe"),
    ]

    conn.executemany(
        "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
        expenses,
    )
    conn.commit()
    conn.close()
