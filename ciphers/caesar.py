"""Caesar shift cipher."""


def encrypt(text: str, shift: int) -> str:
    """Shift alphabetic characters by `shift`, preserving case and punctuation."""
    raise NotImplementedError


def decrypt(text: str, shift: int) -> str:
    """Reverse a Caesar shift."""
    return encrypt(text, -shift)