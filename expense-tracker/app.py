from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from database.db import get_db, init_db, seed_db

app = Flask(__name__)
app.secret_key = "spendly-dev-secret-key"


# ------------------------------------------------------------------ #
# Jinja2 filters                                                      #
# ------------------------------------------------------------------ #

@app.template_filter("inr")
def inr(value):
    """Format a number as Indian Rupee currency: ₹1,234.56"""
    return f"₹{value:,.2f}"


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    if session.get("user_id"):
        return redirect(url_for("profile"))
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")

        errors = []
        if not name or len(name) < 2:
            errors.append("Please enter your full name.")
        if not email or "@" not in email:
            errors.append("Please enter a valid email address.")
        if not password or len(password) < 6:
            errors.append("Password must be at least 6 characters.")
        if password != confirm:
            errors.append("Passwords do not match.")

        if errors:
            for err in errors:
                flash(err, "error")
            return render_template("register.html")

        conn = get_db()
        existing = conn.execute(
            "SELECT id FROM users WHERE email = ?", (email,)
        ).fetchone()

        if existing:
            conn.close()
            flash("An account with this email already exists.", "error")
            return render_template("register.html")

        password_hash = generate_password_hash(password)
        cursor = conn.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
            (name, email, password_hash),
        )
        user_id = cursor.lastrowid
        conn.commit()
        conn.close()

        flash("Account created successfully! Please sign in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        errors = []
        if not email or "@" not in email:
            errors.append("Please enter a valid email address.")
        if not password:
            errors.append("Please enter your password.")

        if errors:
            for err in errors:
                flash(err, "error")
            return render_template("login.html")

        conn = get_db()
        user = conn.execute(
            "SELECT id, password_hash FROM users WHERE email = ?", (email,)
        ).fetchone()
        conn.close()

        if user is None or not check_password_hash(user["password_hash"], password):
            flash("Invalid email or password.", "error")
            return render_template("login.html")

        session["user_id"] = user["id"]
        flash("Welcome back!", "success")
        return redirect(url_for("landing"))

    return render_template("login.html")


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been signed out.", "success")
    return redirect(url_for("landing"))


@app.route("/profile")
def profile():
    if not session.get("user_id"):
        flash("Please sign in to view your profile.", "error")
        return redirect(url_for("login"))

    profile = {
        "user": {
            "name": "Demo User",
            "email": "demo@spendly.com",
            "initials": "DU",
            "member_since": "November 2025",
        },
        "stats": {
            "total_spent": 13614.00,
            "transactions": 8,
            "top_category": "Shopping",
        },
        "categories": [
            {"name": "Food",          "amount": 800.00,  "color": "#1a472a", "pct": 15},
            {"name": "Transport",     "amount": 120.00,  "color": "#2563eb", "pct": 5},
            {"name": "Bills",         "amount": 1500.00, "color": "#c17f24", "pct": 22},
            {"name": "Health",        "amount": 500.00,  "color": "#059669", "pct": 12},
            {"name": "Entertainment", "amount": 299.00,  "color": "#7c3aed", "pct": 8},
            {"name": "Shopping",      "amount": 2400.00, "color": "#c0392b", "pct": 30},
            {"name": "Other",         "amount": 75.00,   "color": "#6b6b6b", "pct": 4},
        ],
        "recent": [
            {"date": "2025-11-18", "desc": "Dinner at Rooftop Cafe", "category": "Food",          "amount": 450.00},
            {"date": "2025-11-16", "desc": "Stationery",              "category": "Other",         "amount": 75.00},
            {"date": "2025-11-14", "desc": "New running shoes",       "category": "Shopping",      "amount": 2400.00},
            {"date": "2025-11-12", "desc": "Netflix + Spotify",       "category": "Entertainment", "amount": 299.00},
            {"date": "2025-11-10", "desc": "Doctor consultation",     "category": "Health",        "amount": 500.00},
        ],
    }
    return render_template("profile.html", profile=profile)


@app.route("/expenses/add")
def add_expense():
    return "Add expense — coming in Step 7"


@app.route("/expenses/<int:id>/edit")
def edit_expense(id):
    return "Edit expense — coming in Step 8"


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    return "Delete expense — coming in Step 9"


if __name__ == "__main__":
    with app.app_context():
        init_db()
        seed_db()
    app.run(debug=True, port=5001)
