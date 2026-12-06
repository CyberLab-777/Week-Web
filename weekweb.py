#!/usr/bin/env python3
import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from database import DB_PATH, init_db

app = Flask(__name__)
app.secret_key = "cyber-lab-secret-key-demonstration-only"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Ensure database exists when server starts
if not os.path.exists(DB_PATH):
    init_db()

@app.route("/")
def index():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, price, description FROM products LIMIT 6")
    products = cursor.fetchall()
    cursor.execute("SELECT id, name, specialty FROM artists")
    artists = cursor.fetchall()
    conn.close()
    return render_template("index.html", products=products, artists=artists)

# -------------------------------------------------------------
# Vulnerable Endpoint: Artists lookup (Matches Acunetix style)
# Supports both /artists?id=1 and /artists.php?artist=1
# -------------------------------------------------------------
@app.route("/artists")
@app.route("/artists.php")
def view_artist():
    artist_id = request.args.get("artist") or request.args.get("id")

    if not artist_id:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, specialty, bio FROM artists")
        all_artists = cursor.fetchall()
        conn.close()
        return render_template("artists.html", artists=all_artists, single=False)

    # VULNERABLE CODE (Educational flaw: direct unvalidated string interpolation)
    # Intentionally vulnerable to UNION-based, Error-based, Boolean, and Time-based SQLi
    query = f"SELECT id, name, specialty, bio FROM artists WHERE id = {artist_id}"

    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(query)
        artist = cursor.fetchone()
        conn.close()
        return render_template("artists.html", artist=artist, single=True, executed_query=query, error=None)
    except Exception as e:
        # Intentionally displaying database error for educational inspection and Error-based SQLi
        return render_template("artists.html", artist=None, single=True, executed_query=query, error=str(e)), 200

# -------------------------------------------------------------
# Vulnerable Endpoint: Products lookup
# -------------------------------------------------------------
@app.route("/products")
@app.route("/products.php")
def view_product():
    product_id = request.args.get("id")

    if not product_id:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, price, description FROM products")
        products = cursor.fetchall()
        conn.close()
        return render_template("products.html", products=products, single=False)

    # VULNERABLE CODE (Direct string interpolation)
    query = f"SELECT id, title, price, description FROM products WHERE id = {product_id}"

    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(query)
        product = cursor.fetchone()
        conn.close()
        return render_template("products.html", product=product, single=True, executed_query=query, error=None)
    except Exception as e:
        return render_template("products.html", product=None, single=True, executed_query=query, error=str(e)), 200

# -------------------------------------------------------------
# Vulnerable Search
# -------------------------------------------------------------
@app.route("/search")
def search():
    query_str = request.args.get("q", "")
    if not query_str:
        return render_template("search.html", results=[], q="", executed_query=None)

    # VULNERABLE: Direct string concatenation in LIKE statement
    raw_sql = f"SELECT id, title, price, description FROM products WHERE title LIKE '%{query_str}%'"

    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(raw_sql)
        results = cursor.fetchall()
        conn.close()
        return render_template("search.html", results=results, q=query_str, executed_query=raw_sql, error=None)
    except Exception as e:
        return render_template("search.html", results=[], q=query_str, executed_query=raw_sql, error=str(e))

# -------------------------------------------------------------
# Vulnerable Login (Authentication Bypass Demonstration)
# -------------------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
@app.route("/login.php", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("uname", "")
        password = request.form.get("pass", "")

        # VULNERABLE: Allows bypass with payload like: admin' --
        query = f"SELECT id, uname, role, email FROM users WHERE uname = '{username}' AND pass = '{password}'"

        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute(query)
            user = cursor.fetchone()
            conn.close()

            if user:
                session["user"] = dict(user)
                flash(f"Successfully logged in as: {user['uname']} (Role: {user['role']})", "success")
                return redirect(url_for("profile"))
            else:
                flash("Invalid username or password.", "danger")
                return render_template("login.html", query=query, error="Invalid credentials")
        except Exception as e:
            flash(f"Database error: {e}", "danger")
            return render_template("login.html", query=query, error=str(e))

    return render_template("login.html", query=None, error=None)

@app.route("/profile")
def profile():
    user = session.get("user")
    if not user:
        return redirect(url_for("login"))
    return render_template("profile.html", user=user)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

# -------------------------------------------------------------
# Educational Remediation Page (Defensive Coding Guide)
# -------------------------------------------------------------
@app.route("/remediation")
def remediation():
    return render_template("remediation.html")

# -------------------------------------------------------------
# Lab Utility: Reset Database
# -------------------------------------------------------------
@app.route("/api/reset-db", methods=["POST"])
def reset_database():
    init_db(force=True)
    return jsonify({"status": "success", "message": "Database reset to original clean state."})

if __name__ == "__main__":
    # Host 0.0.0.0 allows Kali Linux VMs or external test machines to connect via the host IP
    print("\n" + "="*60)
    print("  DEVELOPED BY PRAVEEN")
    print("  CYBER LAB - SQL INJECTION TARGET READY")
    print("  Local URL   : http://127.0.0.1:8080")
    #print("  Target URL  : http://127.0.0.1:8080/artists?id=1")
    #print("  (Also: http://127.0.0.1:8080/artists.php?artist=1)")
    print("="*60 + "\n")
    app.run(host="0.0.0.0", port=8080, debug=False)
