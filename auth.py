import sqlite3
import bcrypt

DB_PATH = "users.db"

def init_db():
    con = sqlite3.connect(DB_PATH)
    con.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT    UNIQUE NOT NULL,
            email    TEXT    UNIQUE NOT NULL,
            password TEXT    NOT NULL
        )
    """)
    con.commit()
    con.close()

def create_user(username, email, password):
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    try:
        con = sqlite3.connect(DB_PATH)
        con.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, hashed)
        )
        con.commit()
        con.close()
        return True, "Account created successfully!"
    except sqlite3.IntegrityError:
        return False, "Username or email already exists."

def login_user(email, password):
    con = sqlite3.connect(DB_PATH)
    row = con.execute(
        "SELECT username, password FROM users WHERE email = ?", (email,)
    ).fetchone()
    con.close()
    if row and bcrypt.checkpw(password.encode(), row[1].encode()):
        return True, row[0]   # returns (success, username)
    return False, None