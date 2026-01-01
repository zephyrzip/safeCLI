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
