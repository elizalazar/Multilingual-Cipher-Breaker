import unicodedata

def normalize(text):
    '''
    Normalizes text via lowercase, stripping accents, and only keeping lettes (a-z).

    Outstanding: Wouldn't work with non-latin alphabets, and letters like æ, œ, and ø get dropped rather than included.
    '''
    text = text.casefold()                                  # Even non-english letters get normalized (within limits)
    decomposed = unicodedata.normalize("NFKD", text)        # Normalizes accents
    letters = []
    for char in decomposed:
        if "a" <= char <= "z":
            letters.append(char)
    new_text = "".join(letters)
    return new_text