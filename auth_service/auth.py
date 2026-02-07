import jwt
from datetime import datetime, timedelta

ACCESS_SECRET = "access123"
REFRESH_SECRET = "refresh123"

def create_access_token(user_id):
    payload = {"sub": user_id, "exp": datetime.utcnow() + timedelta(minutes=15)}
    return jwt.encode(payload, ACCESS_SECRET, algorithm="HS256")

def create_refresh_token(user_id):
    payload = {"sub": user_id, "exp": datetime.utcnow() + timedelta(days=7)}
    return jwt.encode(payload, REFRESH_SECRET, algorithm="HS256")

def verify_access(token):
    return jwt.decode(token, ACCESS_SECRET, algorithms=["HS256"])

def verify_refresh(token):
    return jwt.decode(token, REFRESH_SECRET, algorithms=["HS256"])
