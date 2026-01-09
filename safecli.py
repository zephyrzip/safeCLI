from random import choice
from auth import setup_master_password, verify_master_password, _parse_meta
from crypto_utils import decrypt_data, encrypt_data
from errors import SecretError
from input_utils import secure_input
from secret_model import create_secret, deserialize_secret, serialize_secret
from vault import delete_secret,initialize_vault, list_secret_names, secret_path, update_secret

def print_menu():
    print("\nsafeCLI")
    print("=" * 8)
    print("1. Add new secret")
    print("2. View secret")
    print("3. List secrets")
    print("4. Delete secret")
    print("5. Update secret")
    print("6. Exit")

def add_secret_flow(key):
    name = input("Secret name: ").strip()
    username = input("Username: ").strip()
    password = secure_input("Password: ")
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

    from errors import SecretError

    try:
        encrypted = secret_path(choice).read_bytes()
        plaintext = decrypt_data(key, encrypted)
        secret = deserialize_secret(plaintext)
    except SecretError as e:
        print(f"❌ {e}")
        return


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
    input("\nPress Enter to return to the menu...")

def delete_secret_flow(name: str):
    try:
        confirm = input(
            f"Are you sure you want to permanently delete '{name}'? (y/N): "
        ).strip().lower()

        if confirm != "y":
            print("ℹ️ Deletion cancelled.")
            return

        try:
            print("🔐 Please verify your master password to proceed.")
            verify_master_password()
        except ValueError as e:
            print(str(e))
            print("❌ Deletion aborted.")
            return

        delete_secret(name)
        print(f"🗑️ Secret '{name}' deleted successfully.")

    except FileNotFoundError as e:
        print(f"❌ {e}")

def update_secret_flow(key):
    secrets = list_secret_names()

    if not secrets:
        print("No secrets stored.")
        return

    print("\nStored secrets:")
    for s in secrets:
        print(f" - {s}")

    name = input("\nEnter secret name to update: ").strip().lower()

    if name not in secrets:
        print("❌ Secret not found.")
        return

    try:
        encrypted = secret_path(name).read_bytes()
        plaintext = decrypt_data(key, encrypted)
        secret = deserialize_secret(plaintext)

        print("\nPress Enter to keep existing value.\n")

        new_username = input(f"Username [{secret['username']}]: ").strip()
        new_password = secure_input(
            "New password (leave empty to keep current): "
        ).strip()
        new_notes = input(f"Notes [{secret['notes']}]: ").strip()

        if new_username:
            secret["username"] = new_username
        if new_password:
            secret["password"] = new_password
        if new_notes:
            secret["notes"] = new_notes

        confirm = input("\nConfirm update? (y/N): ").strip().lower()
        if confirm != "y":
            print("❌ Update cancelled.")
            return

        updated_data = serialize_secret(secret)
        encrypted_updated = encrypt_data(key, updated_data)
        update_secret(name, encrypted_updated)

        print(f"✅ Secret '{name}' updated successfully.")

    except SecretError as e:
        print(f"❌ Failed to update secret: {e}")
    except (FileNotFoundError, OSError) as e:
        print(f"❌ File error while updating secret: {e}")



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
                name = input("Enter the name of the secret to delete: ").strip()
                delete_secret_flow(name)
            elif choice == "5":
                update_secret_flow(key) 
            elif choice == "6":
                print("👋 Exiting safeCLI. Goodbye!")
                break
            else:
                print("❌ Invalid choice.")

    except ValueError as e:
        print(e)



if __name__ == "__main__":
    main()
