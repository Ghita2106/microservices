from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

AUTH = "http://127.0.0.1:5001"
PRODUITS = "http://127.0.0.1:5002"
COMMANDES = "http://127.0.0.1:5003"

def verify_token(token):
    r = requests.post(f"{AUTH}/verify", json={"token": token})
    return r.json()

@app.route("/api/login", methods=["POST"])
def api_login():
    r = requests.post(f"{AUTH}/login", json=request.json)
    return jsonify(r.json())

@app.route("/api/produits")
def api_produits():
    r = requests.get(f"{PRODUITS}/produits")
    return jsonify(r.json())

@app.route("/api/commande", methods=["POST"])
def api_commande():
    auth = request.headers.get("Authorization")
    if not auth:
        return jsonify({"error": "Token manquant"}), 401
    token = auth.split(" ")[1]
    v = verify_token(token)
    if not v.get("valid"):
        return jsonify({"error": "Token invalide"}), 401

    data = request.json
    data["user"] = v["user"]
    r = requests.post(f"{COMMANDES}/commande", json=data)
    return jsonify(r.json())

if __name__ == "__main__":
    app.run(port=5000, debug=True)
