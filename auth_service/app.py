from flask import Flask, request, jsonify
from auth import create_access_token, create_refresh_token, verify_refresh, verify_access

app = Flask(__name__)

USERS = {"ghita": "1234", "admin": "admin"}

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    u, p = data.get("username"), data.get("password")
    if u not in USERS or USERS[u] != p:
        return jsonify({"error": "Identifiants invalides"}), 401
    return jsonify({
        "access_token": create_access_token(u),
        "refresh_token": create_refresh_token(u)
    })

@app.route("/refresh", methods=["POST"])
def refresh():
    token = request.json.get("refresh_token")
    payload = verify_refresh(token)
    return jsonify({"access_token": create_access_token(payload["sub"])})

@app.route("/verify", methods=["POST"])
def verify():
    token = request.json.get("token")
    payload = verify_access(token)
    return jsonify({"valid": True, "user": payload["sub"]})

if __name__ == "__main__":
    app.run(port=5001, debug=True)
