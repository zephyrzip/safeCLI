class SecretError(Exception):
    """Base class for secret-related errors."""
    pass


class DecryptionError(SecretError):
    pass


class CorruptSecretError(SecretError):
    pass
