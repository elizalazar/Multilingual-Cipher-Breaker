"""Vigenère polyalphabetic cipher."""


def encrypt(text: str, key: str) -> str:
    """Encrypt `text` with repeating alphabetic `key`.

    Advance the key index only on alphabetic characters.
    """
    raise NotImplementedError


def decrypt(text: str, key: str) -> str:
    """Decrypt Vigenère ciphertext using `key`."""
    raise NotImplementedError