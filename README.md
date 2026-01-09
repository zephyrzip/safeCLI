# 🔐 safeCLI

*Named after the strong fireproof cabinet with a complex lock, used for the storage of valuables.*

A **minimal, offline-first command-line password manager** written in Python.

Got a secret? A password you might forget? Or keys to an application? But you don't want to save it on the Internet or trust the newfangled Password Managers?

`safeCLI` allows you to securely store, view, update, list, and delete secrets (such as passwords and credentials) using **strong encryption** and a **master password** - all without relying on the internet or third-party services.

---

## ✨ Features

- 🔑 **Master Password Protection**

  - First-run setup of a master password
  - Required for accessing secrets
  - Mandatory re-verification before deletion

- 🔒 **Strong Encryption**

  - Secrets are encrypted before being written to disk
  - Plaintext data never persists on storage

- 📦 **Secret Management**

  - Add new secrets
  - View stored secrets
  - Update existing secrets
  - List all secret names
  - Permanently delete secrets (with confirmation)

- 🖥️ **Clean CLI Interface**

  - Simple menu-driven interaction
  - Clear prompts and feedback

- 📴 **Completely Offline**

  - No network usage
  - No cloud sync
  - Full control over your data

---

## 🗂️ Project Structure

```text
safeCLI/
│
├── safecli.py          # Entry point (CLI logic)
├── auth.py             # Master password setup & verification
├── crypto_utils.py     # Encryption / decryption utilities
├── secret_model.py     # Secret serialization & structure
├── vault.py            # File-based secret storage
├── input_utils.py      # Secure input handling
├── errors.py           # Custom error definitions
└── vault/              # Encrypted secrets stored here
```

---

## 🚀 Getting Started

### 1️⃣ Prerequisites

- Python **3.10+** recommended
- No external dependencies required

### 2️⃣ Clone the Repository

```bash
git clone https://github.com/zephyrzip/safeCLI.git
cd safeCLI
```

### 3️⃣ Run the Application

```bash
python safecli.py
```

On first launch, you will be prompted to set up a **master password**.

## ❌**DISCLAIMER:** DO NOT FORGET MASTER PASSWORD. YOU WILL **NOT** BE ABLE TO RESET IT.

---

## 🧭 Usage Guide

Once authenticated, you will see the main menu:

```
safeCLI
========
1. Add new secret
2. View secret
3. List secrets
4. Delete secret
5. Update secret
6. Exit
```

### ➕ Add a Secret

- Provide a unique name
- Enter username, password, and optional notes

### 👁️ View a Secret

- Select a stored secret by name
- Decrypted details are shown temporarily

### 📝 Update a Secret

- Modify username, password, or notes
- Press Enter to keep existing values

### 🗑️ Delete a Secret

- Requires explicit confirmation
- Requires **re-entering the master password**

---

## 🔐 Security Design Notes

- Secrets are encrypted **before** storage
- Master password hash is stored, not the password itself
- Decryption only occurs in memory
- Deletion is irreversible by design

> ## ⚠️ If the master password is lost, secrets **cannot be recovered**.

---

## 🛠️ Design Philosophy

- **Simplicity over complexity**
- **Offline-first security**
- **Explicit confirmations over convenience**
- **Readable, modular code** suitable for learning and review

*Secrets are best kept in command line interface. You don't want anyone peeking in, do you?*

---

### 📌 **~~Limitations~~** (MORE FEATURES!!)

- No password recovery mechanism
- No cloud sync
- Single-user only
- CLI-only interface 

---

## 📈 Future Improvement Ideas

- Multiple Vaults
- Clipboard auto-clear
- Secret categories / tags
- Import/export functionality
- TOTP / 2FA support
- Cross-platform installer

---

## 🧾 Conclusion

`safeCLI` is a focused attempt at building a **secure, transparent, and educational** password manager from scratch. Rather than abstracting security behind libraries and services, the project emphasizes **understanding** - how credentials are stored, encrypted, verified, and protected.

It serves both as:

- A **practical security tool** for personal use, and
- A **portfolio-quality project** demonstrating careful design, defensive programming, and security-conscious thinking.

`safeCLI` will keep your secrets like a __safe__. Locked and at your disposal. 

If you value control over convenience and clarity over magic, `safeCLI` is built for you.

---

👤 **Author**: Sounak Biswas (zephyrzip)

🔒 **Built with Privacy in Mind**
