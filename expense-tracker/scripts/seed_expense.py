import os
import sys
import random
import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "spendly.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# Categories with (weight, min_amount, max_amount, descriptions)
CATEGORIES = [
    # (weight, min, max, [descriptions])
    (30,  50,   800,   ["Groceries at BigBasket", "Lunch at office canteen", "Dinner at Rooftop Cafe",
                         "Swiggy order - biryani", "Zomato - paneer butter masala",
                         "Vegetables from local market", "Chai and samosa at tapri",
                         "Breakfast at Udipi cafe", "Groceries at DMart", "Dinner with friends",
                         "Ice cream from Naturals", "Midnight pizza", "Lunchbox delivery",
                         "Fruits from vendor", "Idli sambar breakfast", "Street food at Juhu Chowpatty"]),
    (15,  20,   500,   ["Metro card recharge", "Ola ride to office", "Uber to airport",
                         "Auto fare to college", "Bus pass renewal", "Petrol at HP station",
                         "Parking at mall", "Cab shared with colleague", "Local train pass",
                         "Fuel at Reliance petrol", "Metro smart card top-up"]),
    (20, 200,  3000,   ["Electricity bill", "Internet broadband", "Mobile postpaid",
                         "Gas cylinder refill", "Water bill", "Maintenance charges - society",
                         "Rent payment", "DTH recharge", "Credit card bill",
                         "Electricity - MSEDCL", "Broadband bill - Airtel", "Monthly rent",
                         "Society maintenance", "Wase bill payment"]),
    (10, 100,  2000,   ["Doctor consultation - Apollo", "Medicines from pharmacy",
                         "Blood test at PathLab", "Dental cleaning", "Eye checkup",
                         "Ayurvedic medicines", "Telemedicine consultation",
                         "Gym membership monthly", "Dermatologist visit", "Physiotherapy session"]),
    (10, 100,  1500,   ["Netflix + Spotify subscription", "BookMyShow - movie tickets",
                         "Prime Video subscription", "Spotify annual plan", "Gaming on Steam",
                         "YouTube Premium", "Concert tickets", "PlayStation subscription",
                         "Cricket match tickets", "Movie night with friends"]),
    (10, 200,  5000,   ["New running shoes - Nike", "Amazon order - headphones",
                         "Clothes from Myntra", "Phone case on Flipkart", "Laptop bag",
                         "Formal shirt - Allen Solly", "Kurta set for festival",
                         "Sneakers - Adidas", "Backpack from Decathlon", "Jewellery from Tanishq"]),
    (5,   50,  1000,   ["Stationery", "Courier charges", "Donation to temple",
                         "Newspaper subscription", "Dog food", "Gift for friend birthday",
                         "Parcel delivery", "Tailor charges", "Grooming kit", "Miscellaneous"]),
]


def random_date_within_past_months(months):
    """Return a random date string within the past `months` months."""
    now = datetime.datetime.now()
    delta_days = months * 30
    random_days = random.randint(0, delta_days)
    d = now - datetime.timedelta(days=random_days)
    return d.strftime("%Y-%m-%d")


def generate_expense():
    """Generate a single random expense tuple."""
    # Pick category using weighted random
    total_weight = sum(w for w, _, _, _ in CATEGORIES)
    r = random.uniform(0, total_weight)
    cumulative = 0
    for entry in CATEGORIES:
        cumulative += entry[0]
        if r <= cumulative:
            weight, lo, hi, descriptions = entry
            break

    amount = round(random.uniform(lo, hi), 2)
    description = random.choice(descriptions)
    date = random_date_within_past_months(6)

    return (amount, "Food", date, description)


def main():
    if len(sys.argv) != 4:
        print("Usage: /seed-expense <user_id> <count> <months>")
        print("Example: /seed-expense 1 50 6")
        sys.exit(1)

    try:
        user_id = int(sys.argv[1])
        count = int(sys.argv[2])
        months = int(sys.argv[3])
    except ValueError:
        print("Usage: /seed-expense <user_id> <count> <months>")
        print("Example: /seed-expense 1 50 6")
        sys.exit(1)

    conn = get_db()

    # Verify user exists
    row = conn.execute("SELECT id, name FROM users WHERE id = ?", (user_id,)).fetchone()
    if row is None:
        conn.close()
        print(f"No user found with id {user_id}.")
        sys.exit(1)

    user_name = row["name"]

    # Generate expenses
    expenses = []
    for _ in range(count):
        amount = round(random.uniform(50, 800), 2)
        category = random.choices(
            ["Food", "Transport", "Bills", "Health", "Entertainment", "Shopping", "Other"],
            weights=[30, 15, 20, 10, 10, 10, 5],
            k=1,
        )[0]

        # Pick description based on category
        cat_descriptions = {
            "Food": ["Groceries at BigBasket", "Lunch at office canteen", "Dinner at Rooftop Cafe",
                     "Swiggy order - biryani", "Zomato - paneer butter masala",
                     "Vegetables from local market", "Chai and samosa at tapri",
                     "Breakfast at Udipi cafe", "Groceries at DMart",
                     "Ice cream from Naturals", "Midnight pizza", "Lunchbox delivery",
                     "Idli sambar breakfast", "Street food at Chowpatty"],
            "Transport": ["Metro card recharge", "Ola ride to office", "Uber to airport",
                          "Auto fare to college", "Bus pass renewal", "Petrol at HP station",
                          "Parking at mall", "Local train pass", "Fuel at Reliance"],
            "Bills": ["Electricity bill", "Internet broadband", "Mobile postpaid",
                      "Gas cylinder refill", "Water bill", "Society maintenance",
                      "DTH recharge", "Credit card bill", "Monthly rent"],
            "Health": ["Doctor consultation - Apollo", "Medicines from pharmacy",
                       "Blood test at PathLab", "Dental cleaning", "Eye checkup",
                       "Physiotherapy session", "Telemedicine consultation"],
            "Entertainment": ["Netflix + Spotify", "BookMyShow - movie tickets",
                              "Prime Video subscription", "Steam game purchase",
                              "Cricket match tickets", "Movie night with friends"],
            "Shopping": ["New running shoes - Nike", "Amazon order - headphones",
                         "Clothes from Myntra", "Laptop bag", "Formal shirt - Allen Solly",
                         "Sneakers - Adidas", "Backpack from Decathlon"],
            "Other": ["Stationery", "Courier charges", "Newspaper subscription",
                      "Dog food", "Gift for friend birthday", "Parcel delivery",
                      "Tailor charges", "Grooming kit"],
        }
        description = random.choice(cat_descriptions[category])

        # Amount ranges per category
        lo, hi = {
            "Food": (50, 800),
            "Transport": (20, 500),
            "Bills": (200, 3000),
            "Health": (100, 2000),
            "Entertainment": (100, 1500),
            "Shopping": (200, 5000),
            "Other": (50, 1000),
        }[category]

        amount = round(random.uniform(lo, hi), 2)

        # Random date within past N months
        now = datetime.datetime.now()
        delta_days = months * 30
        random_days = random.randint(0, delta_days)
        d = now - datetime.timedelta(days=random_days)
        date = d.strftime("%Y-%m-%d")

        expenses.append((user_id, amount, category, date, description))

    # Insert all in a single transaction
    try:
        conn.executemany(
            "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
            expenses,
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        conn.close()
        print(f"Error inserting expenses: {e}")
        sys.exit(1)

    conn.close()

    # Determine date range
    dates = [e[3] for e in expenses]
    min_date = min(dates)
    max_date = max(dates)

    print(f"Inserted {count} expenses for user '{user_name}' (id: {user_id}).")
    print(f"Date range: {min_date} to {max_date}")
    print()
    print("Sample records:")
    print(f"{'ID':<6} {'Amount':>10} {'Category':<15} {'Date':<12} {'Description'}")
    print("-" * 70)
    for e in expenses[:5]:
        print(f"{'':<6} {'Rs.' + str(e[1]):>10} {e[2]:<15} {e[3]:<12} {e[4]}")


if __name__ == "__main__":
    main()
