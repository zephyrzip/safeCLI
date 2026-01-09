from pathlib import Path

DATA_DIR = Path("data")
META_FILE = DATA_DIR / "meta.dat"


def initialize_vault():
    """
    Create vault directory and metadata file if they do not exist.
    This function MUST be safe to call multiple times.
    """
    DATA_DIR.mkdir(exist_ok=True)

    if not META_FILE.exists():
        META_FILE.write_text("version=1\n")


def list_secrets():
    """
    Return a sorted list of all secret files.
    """
    return sorted(DATA_DIR.glob("*.scv"))

def secret_path(name: str) -> Path:
    """
    Return the file path for a given secret name.
    """
    safe_name = name.replace(" ", "_").lower()
    return DATA_DIR / f"{safe_name}.scv"

def list_secret_names():
    """
    Return a list of secret names without extension.
    """
    return [p.stem for p in list_secrets()]

def delete_secret(name: str):
    """
    Delete a secret file by name.
    Raises FileNotFoundError if the secret does not exist.
    """
    path = secret_path(name)

    if not path.exists():
        raise FileNotFoundError(f"No secret named '{name}' found.")

    path.unlink()

def update_secret(name: str, data: bytes):
    """
    Update an existing secret with new encrypted data.
    Raises FileNotFoundError if the secret does not exist.
    """
    path = secret_path(name)

    if not path.exists():
        raise FileNotFoundError(f"No secret named '{name}' found.")

    path.write_bytes(data)