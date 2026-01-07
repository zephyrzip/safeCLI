import json
from datetime import datetime


def create_secret(name, username, password, notes=""):
    return {
        "version": 1,
        "name": name,
        "username": username,
        "password": password,
        "notes": notes,
        "created_at": datetime.utcnow().isoformat()
    }


def serialize_secret(secret: dict) -> bytes:
    return json.dumps(secret, indent=2).encode("utf-8")


def deserialize_secret(data: bytes) -> dict:
    return json.loads(data.decode("utf-8"))
