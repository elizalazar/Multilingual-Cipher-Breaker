"""Caesar cipher cracker using chi-squared frequency analysis"""

from ciphers.caesar import ALPHABET, caesar
from crackers.frequency import chi_squared

def crack_caesar(ciphertext: str, ref_freqs: list[float], alphabet: str = ALPHABET) -> int:
    '''
    Find and return the Caesar shift that was used to encrypt 'ciphertext' by testing each
    possible shift and picking the lowest chi-squared score
    '''
    best_shift = 0
    best_score = float("inf")

    for shift in range(len(alphabet)):
        candidate = caesar(ciphertext, -shift, alphabet)
        score = chi_squared(candidate, ref_freqs, alphabet)
        if score < best_score:
            best_score = score
            best_shift = shift

    return best_shift