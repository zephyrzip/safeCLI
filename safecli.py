from vault import initialize_vault, secret_path
from auth import setup_master_password, verify_master_password, _parse_meta
from crypto_utils import encrypt_data
from secret_model import create_secret, serialize_secret
from input_utils import masked_input
from vault import list_secret_names, secret_path
from crypto_utils import decrypt_data
from secret_model import deserialize_secret



def main():
    initialize_vault()
    meta = _parse_meta()

    if "password_hash" not in meta:
        setup_master_password()

    try:
        key = verify_master_password()
        print("🔓 Access granted.")

        # TEMP: add one secret
        name = input("Secret name: ")
        username = input("Username: ")
        password = masked_input("Password: ")
        notes = input("Notes (optional): ")

        secret = create_secret(name, username, password, notes)
        data = serialize_secret(secret)
        encrypted = encrypt_data(key, data)

        path = secret_path(name)
        path.write_bytes(encrypted)

        print(f"✅ Secret '{name}' stored securely.")

    except ValueError as e:
        print(e)

    secrets = list_secret_names()

    if not secrets:
        print("No secrets stored yet.") 
        return
    
    print("\nStored secrets:")
    for name in secrets:
        print(f"- {name}")

    choice = input("\nEnter the name of the secret to view: ").strip() 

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


if __name__ == "__main__":
    main()
