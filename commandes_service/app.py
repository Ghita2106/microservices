from flask import Flask, request, jsonify
from db import init_db, get_db

app = Flask(__name__)
init_db()

@app.route("/commande", methods=["POST"])
def create_commande():
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO commandes (user, total) VALUES (?, ?)",
                (data["user"], data["total"]))
    conn.commit()
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(port=5003, debug=True)
