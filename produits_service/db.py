import sqlite3, os

DB = os.path.join(os.path.dirname(__file__), "produits.db")

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS produits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT, prix REAL
        )
    """)
    cur.execute("INSERT INTO produits (nom, prix) VALUES ('Bague', 100)")
    cur.execute("INSERT INTO produits (nom, prix) VALUES ('Collier', 150)")
    conn.commit()
    conn.close()
