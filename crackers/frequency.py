"""Letter frequency analysis and statistical scoring helpers"""

from collections import Counter

from ciphers.caesar import ALPHABET
from utils import normalize

def letter_frequencies(text: str, alphabet: str = ALPHABET) -> list[float]:
    '''
    Return the relative frequency of each letter in 'alphabet' within 'text'
    '''
    letters = normalize(text)
    counts = Counter(letters)
    total = len(letters)

    frequencies: list[float] = []
    for char in alphabet:
        freq = counts[char] / total
        frequencies.append(max(freq, 1e-6))
    return frequencies

def chi_squared(text: str, ref_freqs: list[float], alphabet: str = ALPHABET) -> float:
    '''
    Compute the chi-squared statistic comparing 'text' against 'ref_freqs'.
    Lower values indicate a closer match to the reference language
    '''
    letters = normalize(text)
    total = len(letters)
    if total == 0:
        return float("inf")

    counts = Counter(letters)
    score = 0.0
    for i, char in enumerate(alphabet):
        expected = ref_freqs[i] * total
        observed = counts[char]
        score += (observed - expected) ** 2 / expected
    return score

def ioc(text: str) -> float:
    '''
    Calculate the Index of Coincidence for 'text' after normalization
    '''
    letters = normalize(text)
    total = len(letters)
    if total < 2:
        return 0.0

    counts = Counter(letters)
    pairs = 0
    for count in counts.values():
        pairs += count * (count - 1)
    return pairs / (total * (total - 1))