import sqlite3

conn = sqlite3.connect("app/data/app.db")
cur = conn.cursor()

cur.execute("""
INSERT INTO users (email, password)
VALUES ("test@test.com", "1234")
""")

conn.commit()
conn.close()

print("✔ Utilisateur créé")
