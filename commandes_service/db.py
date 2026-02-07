import sqlite3, os

DB = os.path.join(os.path.dirname(__file__), "commandes.db")

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS commandes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user TEXT, total REAL
        )
    """)
    conn.commit()
    conn.close()
