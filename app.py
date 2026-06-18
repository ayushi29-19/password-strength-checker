from flask import Flask, render_template, request, session, jsonify
import sqlite3
import re

app = Flask(__name__)
app.secret_key = "cyber_secret_key"


# -----------------------------
# DATABASE SETUP
# -----------------------------

def init_db():
    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS passwords(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()


# -----------------------------
# LOGIN PAGE
# -----------------------------

@app.route("/")
def login():
    return render_template("login.html")


# -----------------------------
# WELCOME PAGE
# -----------------------------

@app.route("/welcome", methods=["POST"])
def welcome():

    username = request.form["username"]

    session["username"] = username

    return render_template(
        "welcome.html",
        username=username
    )


# -----------------------------
# ANALYZER PAGE
# -----------------------------

@app.route("/analyzer")
def analyzer():

    if "username" not in session:
        return render_template("login.html")

    return render_template("analyzer.html")


# -----------------------------
# PASSWORD CHECK API
# -----------------------------

@app.route("/check", methods=["POST"])
def check_password():

    password = request.form["password"]

    score = 0
    suggestions = []

    # Length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append(
            "Use at least 8 characters"
        )

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append(
            "Add uppercase letters"
        )

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append(
            "Add lowercase letters"
        )

    # Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append(
            "Add numbers"
        )

    # Special Characters
    if re.search(r"[!@#$%^&*()_+=<>?/]", password):
        score += 1
    else:
        suggestions.append(
            "Add special characters"
        )

    # -------------------------
    # CHECK PASSWORD REUSE
    # -------------------------

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM passwords WHERE password=?",
        (password,)
    )

    existing = cursor.fetchone()

    reused = False

    if existing:
        reused = True
        suggestions.append(
            "This password has already been used before"
        )

    else:
        cursor.execute(
            "INSERT INTO passwords(password) VALUES(?)",
            (password,)
        )

        conn.commit()

    conn.close()

    # -------------------------
    # STRENGTH LEVEL
    # -------------------------

    if score <= 2:
        strength = "Weak"

    elif score <= 4:
        strength = "Medium"

    else:
        strength = "Strong"

    return jsonify({
        "strength": strength,
        "reused": reused,
        "suggestions": suggestions
    })


# -----------------------------
# RUN APP
# -----------------------------

if __name__ == "__main__":
    app.run(debug=True)