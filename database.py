import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "acuart.db")

def init_db(force=False):
    """Initializes the SQLite database with mock tables and data for educational lab demonstration."""
    if os.path.exists(DB_PATH) and not force:
        print(f"[*] Database already exists at: {DB_PATH}")
        return

    if os.path.exists(DB_PATH) and force:
        os.remove(DB_PATH)
        print(f"[*] Resetting database at: {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Enable foreign keys
    cursor.execute("PRAGMA foreign_keys = ON;")

    # 1. Table: artists
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS artists (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        specialty TEXT NOT NULL,
        bio TEXT NOT NULL
    );
    """)

    # 2. Table: products
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        price REAL NOT NULL,
        description TEXT NOT NULL,
        artist_id INTEGER,
        FOREIGN KEY (artist_id) REFERENCES artists(id)
    );
    """)

    # 3. Table: users (Confidential demo table for student sqlmap data extraction)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        uname TEXT NOT NULL UNIQUE,
        pass TEXT NOT NULL,
        email TEXT NOT NULL,
        role TEXT NOT NULL,
        phone TEXT NOT NULL,
        cc_last4 TEXT NOT NULL
    );
    """)

    # 4. Table: categories
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    );
    """)

    # Seed Artists
    artists_data = [
        (1, "r4w art", "Digital Surrealism", "Independent digital creator specializing in geometric abstraction and vaporwave aesthetics."),
        (2, "Elena Rostova", "Oil & Canvas Impressionism", "Renowned landscape and portrait artist with exhibitions in European modern galleries."),
        (3, "Marcus Vance", "Sculpture & Clay", "Contemporary urban sculptor exploring industrial themes and reclaimed metals."),
        (4, "Aria Chen", "Minimalist Ink", "Contemporary East Asian minimalist ink wash paintings on traditional handmade paper.")
    ]
    cursor.executemany("INSERT INTO artists (id, name, specialty, bio) VALUES (?, ?, ?, ?)", artists_data)

    # Seed Products
    products_data = [
        (1, "Neon Solitude", 149.99, "Signed limited-edition holographic print (18x24).", 1),
        (2, "Echoes of Dawn", 320.00, "Original oil study on stretched linen canvas.", 2),
        (3, "Cybernetic Genesis", 85.50, "Archival museum-quality metallic pigment print.", 1),
        (4, "Industrial Fragment #4", 450.00, "Brushed bronze and concrete miniature sculpture.", 3),
        (5, "Whispering Mist", 210.00, "Black ink on Mulberry paper, framed.", 4)
    ]
    cursor.executemany("INSERT INTO products (id, title, price, description, artist_id) VALUES (?, ?, ?, ?, ?)", products_data)

    # Seed Users (Demo targets for sqlmap: uname, pass, email, cc_last4)
    users_data = [
        (1, "Praveen", "Admin@Secure2026!", "admin@acuart.local", "Administrator", "+1-555-0199", "8821"),
        (2, "john_doe", "P@ssw0rd123", "john.doe@targetmail.com", "Customer", "+1-555-0142", "4112"),
        (3, "elena_r", "Sunflower#77", "elena@rostova-art.org", "Vendor", "+1-555-0188", "9034"),
        (4, "bob_smith", "SmithyCraft!8", "bob.smith@artbuyer.net", "Customer", "+1-555-0131", "5543"),
        (5, "test", "test", "testuser@acuart.local", "Guest", "+1-555-0100", "0000")
    ]
    cursor.executemany("INSERT INTO users (id, uname, pass, email, role, phone, cc_last4) VALUES (?, ?, ?, ?, ?, ?, ?)", users_data)

    # Seed Categories
    categories_data = [
        (1, "Paintings"),
        (2, "Prints & Posters"),
        (3, "Sculptures"),
        (4, "Digital Art")
    ]
    cursor.executemany("INSERT INTO categories (id, name) VALUES (?, ?)", categories_data)

    conn.commit()
    conn.close()
    print(f"[+] Local SQLite database successfully initialized at: {DB_PATH}")

if __name__ == "__main__":
    init_db(force=True)
