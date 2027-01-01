"""Caesar shift cipher."""

import string

ALPHABET = string.ascii_lowercase

def shift_char(char: str, shift: int, alphabet: str = ALPHABET) -> str:
    '''
    Return 'char' shifted forward by 'shift' places within 'alphabet'.
    '''
    pos = alphabet.index(char)
    new_pos = (pos + shift) % len(alphabet)
    return alphabet[new_pos]

def caesar(text: str, shift: int, alphabet: str = ALPHABET) -> str:
    '''
    Apply a Caesar shift to 'text', preserving letter case and other characters.
    '''
    result: list[str] = []
    for char in text:
        if char in alphabet:
            new = shift_char(char, shift, alphabet)
            result.append(new)
        elif char.lower() in alphabet:
            new = shift_char(char.lower(), shift, alphabet)
            new = new.upper()
            result.append(new)
        else:
            result.append(char)
    return "".join(result)    