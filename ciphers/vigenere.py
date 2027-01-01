"""Vigenère polyalphabetic cipher."""

from ciphers.caesar import ALPHABET, caesar

def vigenere(text: str, key: str, decrypt: bool = False, alphabet: str = ALPHABET) -> str:
    '''
    Apply a Vigenère cipher to 'text' using 'key', advancing only on 'alphabet' letters
    '''
    normalized_key = key.lower()
    if not normalized_key:
        raise ValueError("key must not be empty")

    shifts = [alphabet.index(k) for k in normalized_key]
    if decrypt:
        shifts = [-s for s in shifts]

    result: list[str] = []
    key_index = 0
    for char in text:
        if char in alphabet or char.lower() in alphabet:
            shift = shifts[key_index % len(shifts)]
            result.append(caesar(char, shift, alphabet))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)