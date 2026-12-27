"""Text normalization, letter frequencies, and chi-squared scoring."""


def normalize_letters(text: str) -> str:
    """Strip accents (via unicodedata), lowercase, and keep ASCII a-z letters."""
    raise NotImplementedError


def letter_counts(text: str) -> tuple[list[int], int]:
    """Return (26 letter counts, total letter count)."""
    raise NotImplementedError


def reference_frequencies(corpus: str, floor: float = 1e-6) -> list[float]:
    """Compute 26 reference letter probabilities summing to 1 from `corpus`."""
    raise NotImplementedError


def chi_squared(text: str, ref_freqs: list[float]) -> float:
    """Return chi-squared distance between `text` and `ref_freqs`."""
    raise NotImplementedError