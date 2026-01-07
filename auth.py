import hashlib
import secrets
from input_utils import masked_input
from pathlib import Path

DATA_DIR = Path("data")
META_FILE = DATA_DIR / "meta.dat"


def _parse_meta():
    """
    Read meta.dat into a dictionary.
    """
    meta = {}
    if not META_FILE.exists():
        return meta

    for line in META_FILE.read_text().splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            meta[key.strip()] = value.strip()
    return meta


def _write_meta(meta):
    """
    Write metadata dictionary back to meta.dat.
    """
    lines = [f"{k}={v}" for k, v in meta.items()]
    META_FILE.write_text("\n".join(lines) + "\n")


def _derive_key(password: str, salt: bytes, iterations: int) -> bytes:
    """
    Derive a cryptographic key from the password.
    """
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        iterations,
        dklen=32,
    )


def setup_master_password():
    """
    First-time setup of master password.
    """
    print("🔐 First-time setup: Create a master password")

    while True:
        pw1 = masked_input("Enter master password: ")
        pw2 = masked_input("Confirm master password: ")

        if pw1 != pw2:
            print("❌ Passwords do not match. Try again.")
            continue

        if len(pw1) < 8:
            print("❌ Password must be at least 8 characters.")
            continue

        break

    salt = secrets.token_bytes(16)
    iterations = 200_000

    key = _derive_key(pw1, salt, iterations)
    password_hash = hashlib.sha256(key).hexdigest()

    meta = {
        "version": "1",
        "salt": salt.hex(),
        "iterations": str(iterations),
        "password_hash": password_hash,
    }

    _write_meta(meta)
    print("✅ Master password set successfully.")


def verify_master_password() -> bytes:
    """
    Verify master password and return derived key.
    """
    meta = _parse_meta()

    salt = bytes.fromhex(meta["salt"])
    iterations = int(meta["iterations"])
    stored_hash = meta["password_hash"]

    pw = masked_input("Enter master password: ")
    key = _derive_key(pw, salt, iterations)

    if hashlib.sha256(key).hexdigest() != stored_hash:
        raise ValueError("❌ Incorrect master password.")

    return key
