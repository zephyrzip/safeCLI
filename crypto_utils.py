from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import secrets


def encrypt_data(key: bytes, plaintext: bytes) -> bytes:
    """
    Encrypt plaintext using AES-GCM.
    Returns nonce + ciphertext.
    """
    aesgcm = AESGCM(key)
    nonce = secrets.token_bytes(12)
    ciphertext = aesgcm.encrypt(nonce, plaintext, None)
    return nonce + ciphertext


def decrypt_data(key: bytes, data: bytes) -> bytes:
    """
    Decrypt data using AES-GCM.
    Expects nonce + ciphertext.
    """
    nonce = data[:12]
    ciphertext = data[12:]
    aesgcm = AESGCM(key)
    return aesgcm.decrypt(nonce, ciphertext, None)
