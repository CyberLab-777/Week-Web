# Week-Web
SQL injection supported Vulnerabil web-site

CYBER LAB_777  /  PROJECT USER GUIDE
AcuArt Gallery • Educational SQL Injection Lab

1. Project overview

Week-Web is a Python Flask web application that simulates an art gallery. It uses a local SQLite database and intentionally insecure SQL queries to teach SQL injection and defensive programming. Run it only in an isolated, authorized lab. Do not expose it to the internet or store real personal data in it.

2. Required software

Python 3, pip, Flask, a web browser. SQLite is included in Python through sqlite3. No separate database server is required.

3. Run on Windows

Open Command Prompt inside the Week-Web folder, then run:

python -m pip install flask
python weekweb.py

If Python is not installed, install Python 3 first and enable its PATH option.

4. Run on Kali Linux

Open a terminal in the directory containing Week-Web.

cd Week-Web
python -m pip install flask
python weekweb.py

***If Globally seted just open a Terminal In any location & Type :***

weekweb

5. Run and stop the website

http://127.0.0.1:8080

Open the address in your browser while the server is running. Press Ctrl+C in the terminal to stop it. The supplied server binds to 0.0.0.0; use an isolated network or change the host to 127.0.0.1 for local-only access.

6. How the project works

Browser → Flask routes (weekweb.py) → SQLite queries (acuart.db) → HTML templates → Browser. Flask receives requests, retrieves database records and renders HTML. CSS controls the appearance. The database is created automatically if missing.

7. Main files and folders

weekweb.py — Main Flask server, routes, login and reset functionality.
database.py — Creates and populates the SQLite database.
acuart.db — Existing local database containing demonstration records.
templates/ — HTML pages for gallery, artists, products, search, login and remediation.
static/style.css — Website styling.
README.md / Global-Setup.txt — Original lab instructions and launcher notes.

8. Website features

/  —  Gallery homepage
/artists?id=1  —  Artist details
/products?id=1  —  Product details
/search?q=Neon  —  Product search
/login  —  Login form
/remediation  —  Defensive coding explanation

9. Database and security lesson

The seed script creates artists, products, users and categories tables, with 4 artists, 5 products, 5 demo users and 4 categories. The artist, product, search and login routes directly interpolate input into SQL. This is intentionally unsafe. The remediation page explains parameterized queries, which separate SQL instructions from user-supplied values.
query = "SELECT id, name, specialty, bio FROM artists WHERE id = ?"
cursor.execute(query, (artist_id,))
The remediation page is educational; visiting it does not repair the vulnerable routes. The application also uses plaintext demo passwords and a fixed session secret, so it is not suitable for production.

10. Optional global command Set-Up on Kali

The following launcher assumes Week-Web is stored directly in your home directory and the virtual environment from section 4 exists. Adjust the path if you moved the project.

sudo nano /usr/local/bin/weekweb

Paste the following into the launcher:

#!/bin/bash
PROJECT_DIR="$HOME/Week-Web"
cd "$PROJECT_DIR" || exit 1
exec "$PROJECT_DIR/.venv/bin/python" "$PROJECT_DIR/weekweb.py" "$@"

Save with Ctrl+O, Enter, then Ctrl+X.
Set executable permissions and verify:

sudo chmod +x /usr/local/bin/weekweb
which weekweb
weekweb

To remove only the global command later:

sudo rm /usr/local/bin/weekweb

11. Reset the database

Use the reset control in the website navigation, or stop the server and run the following inside the project directory with the appropriate Python environment active:
python database.py
Warning: running database.py directly deletes and recreates the database, removing any changes to demo records.

12. Troubleshooting

No module named flask: activate the virtual environment (if used) and install Flask with the same Python interpreter.
Address already in use: stop the other service using port 8080.
Website not loading: verify the server is running and the URL includes port 8080.
File not found: check that you are inside Week-Web.
