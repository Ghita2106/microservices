import sqlite3

conn = sqlite3.connect("app/data/app.db")
cur = conn.cursor()

cur.execute("""
INSERT INTO produits (nom, categorie, prix, description, stock)
VALUES 
    ("Bague en argent", "bague", 120, "Bague en argent 925 avec zircon", 10),
    ("Collier doré minimaliste", "collier", 80, "Elegant collier doré fin", 5),
    ("Bracelet perlé", "bracelet", 60, "Bracelet avec perles naturelles", 15)
""")

conn.commit()
conn.close()

print("✔ Produits ajoutés avec succès !")
