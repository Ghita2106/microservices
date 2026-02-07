from flask import Flask, jsonify
from db import get_db, init_db

app = Flask(__name__)
init_db()

@app.route("/produits")
def produits():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM produits")
    return jsonify([dict(r) for r in cur.fetchall()])

if __name__ == "__main__":
    app.run(port=5002, debug=True)
