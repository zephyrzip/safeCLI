from vault import initialize_vault
from input_utils import masked_input
from auth import setup_master_password, verify_master_password, _parse_meta
from pathlib import Path


META_FILE = Path("data") / "meta.dat"


def main():
    initialize_vault()

    if "password_hash" not in META_FILE.read_text():
        setup_master_password()

    try:
        key = verify_master_password()
        print("🔓 Access granted.")
        print(f"Derived key length: {len(key)} bytes")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
