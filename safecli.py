from vault import initialize_vault, list_secrets

def main():
    initialize_vault()
    secrets = list_secrets()
    print(f"Vault initialized. Secrets found: {len(secrets)}")


if __name__ == "__main__":
    main()