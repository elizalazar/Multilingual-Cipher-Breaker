"""Monoalphabetic substitution cipher."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def apply_key(text: str, key: str) -> str:
    """Map letters in `text` through a 26-letter permutation `key`."""
    raise NotImplementedError


def invert_key(key: str) -> str:
    """Return the inverse 26-letter permutation for decryption."""
    raise NotImplementedError


def encrypt(text: str, key: str) -> str:
    """Encrypt `text` using substitution permutation `key`."""
    return apply_key(text, key)


def decrypt(text: str, key: str) -> str:
    """Decrypt `text` using encryption permutation `key`."""
    return apply_key(text, invert_key(key))