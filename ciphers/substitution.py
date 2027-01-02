"""Monoalphabetic substitution cipher."""

import random

from ciphers.caesar import ALPHABET

def random_key(alphabet: str = ALPHABET) -> str:
    '''
    Generate a random substitution key by shuffling 'alphabet'
    '''
    letters = list(alphabet)
    random.shuffle(letters)
    return "".join(letters)

def invert_key(key: str, alphabet: str = ALPHABET) -> str:
    '''
    Return the inverse of 'key' so it can be used to reverse a substitution
    '''
    inverse = [""] * len(alphabet)
    for i, char in enumerate(key):
        pos = alphabet.index(char)
        inverse[pos] = alphabet[i]
    return "".join(inverse)

def substitute(text: str, key: str, alphabet: str = ALPHABET) -> str:
    '''
    Replace each letter in 'text' with the corresponding letter in 'key', 
    preserving letter case and leaving other characters unchanged.
    '''
    result: list[str] = []
    for char in text:
        if char in alphabet:
            pos = alphabet.index(char)
            result.append(key[pos])
        elif char.lower() in alphabet:
            pos = alphabet.index(char.lower())
            result.append(key[pos].upper())
        else:
            result.append(char)
    return "".join(result)

def encrypt(text: str, key: str, alphabet: str = ALPHABET) -> str:
    '''
    Encrypt 'text' using the substitution 'key'
    '''
    return substitute(text, key, alphabet)

def decrypt(text: str, key: str, alphabet: str = ALPHABET) -> str:
    '''
    Decrypt 'text' by substituting with the inverse of 'key'
    '''
    inverted = invert_key(key)
    return substitute(text, inverted, alphabet)