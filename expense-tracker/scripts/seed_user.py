import os
import sys
import random
import datetime

# Add the project root to the path so we can import database.db
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from werkzeug.security import generate_password_hash
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "spendly.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# Realistic Indian first and last names from various regions
FIRST_NAMES = [
    "Aarav", "Vihaan", "Aditya", "Arjun", "Rahul", "Priya", "Ananya", "Diya",
    "Kavya", "Neha", "Riya", "Isha", "Aryan", "Dev", "Krishna", "Siddharth",
    "Meera", "Pooja", "Shreya", "Kiran", "Rohit", "Amit", "Sneha", "Deepika",
    "Rajesh", "Anil", "Suresh", "Vikram", "Nikhil", "Parth", "Tara", "Saanvi",
    "Reyansh", "Advik", "Dhruv", "Ishaan", "Yash", "Manish", "Gaurav", "Swati",
    "Nisha", "Preeti", "Ritu", "Varsha", "Alok", "Prakash", "Sanjay", "Ravi",
    "Lakshmi", "Divya", "Harini", "Aishwarya", "Snehal", "Tejas", "Himanshu",
    "Kunal", "Varun", "Arnav", "Kabir", "Om", "Rishi", "Mihir", "Pranav",
    "Sakshi", "Aanya", "Navya", "Prisha", "Saisha", "Aadya", "Kiara", "Zara",
]

LAST_NAMES = [
    "Sharma", "Verma", "Gupta", "Singh", "Patel", "Reddy", "Iyer", "Joshi",
    "Kumar", "Agarwal", "Rao", "Choudhary", "Mishra", "Pandey", "Thakur",
    "Malhotra", "Kapoor", "Mehta", "Shah", "Desai", "Nair", "Menon", "Rajan",
    "Kulkarni", "Hebbar", "Gowda", "Naidu", "Pillai", "Bhat", "Krishnan",
    "Shetty", "Hegde", "Prabhu", "Nambiar", "Varghese", "Thomas", "Samuel",
    "Banerjee", "Chatterjee", "Mukherjee", "Dutta", "Ghosh", "Sen", "Das",
    "Biswas", "Roy", "Jha", "Yadav", "Maurya", "Chauhan", "Rathore",
    "Saxena", "Tiwari", "Dubey", "Srivastava", "Bhatt", "Purohit", "Ojha",
]

DOMAINS = ["gmail.com", "yahoo.in", "outlook.com", "hotmail.com", "rediffmail.com"]


def generate_indian_user():
    """Generate a random Indian user with unique email."""
    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)

    # Build email from name with random 2-3 digit suffix
    suffix = random.randint(10, 999)
    email_local = f"{first.lower()}.{last.lower()}{suffix}"
    domain = random.choice(DOMAINS)
    email = f"{email_local}@{domain}"

    password_hash = generate_password_hash("password123")
    created_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return first, last, email, password_hash, created_at


def main():
    # Ensure tables exist
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        );
    """)
    conn.commit()

    # Generate user with unique email
    first, last, email, password_hash, created_at = generate_indian_user()

    for _ in range(100):  # max attempts to find unique email
        row = conn.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if row is None:
            break
        first, last, email, password_hash, created_at = generate_indian_user()

    name = f"{first} {last}"

    cursor = conn.execute(
        "INSERT INTO users (name, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
        (name, email, password_hash, created_at),
    )
    user_id = cursor.lastrowid
    conn.commit()
    conn.close()

    print(f"User seeded successfully!")
    print(f"  id:       {user_id}")
    print(f"  name:     {name}")
    print(f"  email:    {email}")


if __name__ == "__main__":
    main()
