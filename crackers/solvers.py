"""Automated crackers for Caesar, Vigenère, and substitution ciphers."""


def crack_caesar(ciphertext: str, ref_freqs: list[float]) -> int:
    """Return the shift (0-25) minimizing chi-squared distance."""
    raise NotImplementedError


def index_of_coincidence(letters: str) -> float:
    """Compute Index of Coincidence for normalized letters."""
    raise NotImplementedError


def best_key_length(letters: str, max_len: int = 20, tolerance: float = 0.005) -> int:
    """Return the smallest key length within `tolerance` of peak average IoC."""
    raise NotImplementedError


def crack_vigenere(ciphertext: str, ref_freqs: list[float], max_len: int = 20) -> str:
    """Recover the lowercase Vigenère key string."""
    raise NotImplementedError


def crack_substitution(
    ciphertext: str,
    logp: dict[str, float],
    floor: float,
    restarts: int = 20,
    iters: int = 5000,
) -> str:
    """Recover a 26-letter decryption mapping via random-restart hill climbing."""
    raise NotImplementedError