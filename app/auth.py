import jwt
from datetime import datetime, timedelta
from flask import request, jsonify
from functools import wraps

SECRET = "supersecretkey"
REFRESH_SECRET = "refreshsecretkey"

# ------------------------------------------------
# CRÉATION DES TOKENS
# ------------------------------------------------
def create_access_token(user_id):
    payload = {
        "sub": user_id,
        "exp": datetime.utcnow() + timedelta(minutes=15)
    }
    return jwt.encode(payload, SECRET, algorithm="HS256")

def create_refresh_token(user_id):
    payload = {
        "sub": user_id,
        "exp": datetime.utcnow() + timedelta(days=7)
    }
    return jwt.encode(payload, REFRESH_SECRET, algorithm="HS256")


# ------------------------------------------------
# VÉRIFICATION DES TOKENS
# ------------------------------------------------
def verify_access(token):
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        raise Exception("Token expiré")
    except jwt.InvalidTokenError:
        raise Exception("Token invalide")


def verify_refresh(token):
    try:
        return jwt.decode(token, REFRESH_SECRET, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        raise Exception("Refresh token expiré")
    except jwt.InvalidTokenError:
        raise Exception("Refresh token invalide")


# ------------------------------------------------
# DÉCORATEUR PROTÉGÉ
# ------------------------------------------------
def token_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return jsonify({"error": "Token manquant"}), 401

        try:
            token = auth_header.split(" ")[1]
            payload = verify_access(token)
            request.user_id = payload["sub"]
        except Exception as e:
            return jsonify({"error": str(e)}), 401

        return f(*args, **kwargs)
    return wrapper
