from vault import initialize_vault, secret_path
from auth import setup_master_password, verify_master_password, _parse_meta
from crypto_utils import encrypt_data
from secret_model import create_secret, serialize_secret
from input_utils import masked_input
from vault import list_secret_names, secret_path
from crypto_utils import decrypt_data
from secret_model import deserialize_secret

def print_menu():
    print("\nsafeCLI")
    print("=" * 8)
    print("1. Add new secret")
    print("2. View secret")
    print("3. List secrets")
    print("4. Exit")

def add_secret_flow(key):
    name = input("Secret name: ").strip()
    username = input("Username: ").strip()
    password = masked_input("Password: ")
    notes = input("Notes (optional): ").strip()

    secret = create_secret(name, username, password, notes)
    data = serialize_secret(secret)
    encrypted = encrypt_data(key, data)

    path = secret_path(name)
    if path.exists():
        print("❌ A secret with this name already exists.")
        return

    path.write_bytes(encrypted)
    print(f"✅ Secret '{name}' stored.")

def view_secret_flow(key):
    secrets = list_secret_names()

    if not secrets:
        print("No secrets stored.")
        return

    print("\nStored secrets:")
    for s in secrets:
        print(f" - {s}")

    choice = input("\nEnter secret name: ").strip()
    if choice not in secrets:
        print("❌ Secret not found.")
        return

    encrypted = secret_path(choice).read_bytes()
    plaintext = decrypt_data(key, encrypted)
    secret = deserialize_secret(plaintext)

    print("\n🔐 Secret Details")
    print("-" * 20)
    print(f"Name     : {secret['name']}")
    print(f"Username : {secret['username']}")
    print(f"Password : {secret['password']}")
    print(f"Notes    : {secret['notes']}")
    print(f"Created  : {secret['created_at']}")

def list_secrets_flow():
    secrets = list_secret_names()
    if not secrets:
        print("No secrets stored.")
        return

    print("\nStored secrets:")
    for s in secrets:
        print(f" - {s}")


def main():
    initialize_vault()
    meta = _parse_meta()

    if "password_hash" not in meta:
        setup_master_password()

    try:
        key = verify_master_password()
        print("🔓 Access granted.")

        while True:
            print_menu()
            choice = input("\nChoice: ").strip()

            if choice == "1":
                add_secret_flow(key)
            elif choice == "2":
                view_secret_flow(key)
            elif choice == "3":
                list_secrets_flow()
            elif choice == "4":
                print("👋 Exiting safeCLI.")
                break
            else:
                print("❌ Invalid choice.")

    except ValueError as e:
        print(e)



if __name__ == "__main__":
    main()
