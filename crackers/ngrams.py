"""Quadgram log-probability tables and scoring."""


def build_quadgrams(corpus: str) -> tuple[dict[str, float], float]:
    """Return (quadgram_log10_probs, unseen_floor) computed from `corpus`."""
    raise NotImplementedError


def score_quadgrams(text: str, logp: dict[str, float], floor: float) -> float:
    """Sum log10 quadgram probabilities across `text` (higher is better)."""
    raise NotImplementedError