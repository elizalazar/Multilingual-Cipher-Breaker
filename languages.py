from dataclasses import dataclass
from pathlib import Path
from functools import lru_cache

from crackers.frequency import letter_frequencies
from crackers.substitution_cracker import build_quadgrams

DATA_DIR = Path(__file__).parent / "data"                                   # Resolving the corpus files relative to module instead of working directory

def strip_gutenberg(raw):
    '''
    Removing the Project Gutenberg footer first so the start index stays valid
    '''
    start = raw.find("*** START OF")
    end = raw.find("*** END OF")
    if end != -1:
        raw = raw[:end]
    if start != -1:
        newline = raw.find("\n", start)
        if newline != -1:
            raw = raw[newline + 1:]
    return raw

def split_corpus(text, train_fraction = 0.8):
    '''
    Keep the training and test text separate to avoid testing on training data
    '''
    cut = int(len(text) * train_fraction)
    train_text = text[:cut]
    test_text = text[cut:]
    return train_text, test_text

@dataclass
class LanguageModel:
    name: str
    freqs: list                                                             # Expected single-letter frequencies from training split
    quadgrams: dict                                                         # Log-probability table for four-letter sequences
    floor: float                                                            # Fallback log probability for unseen quadgrams
    test_text: str                                                          # Held-out text reserved for benchmarking crackers

@lru_cache(maxsize=None)
def load_language(name):
    '''
    Cache each loaded language so repeated calls skip re-reading and recounting
    '''
    raw = (DATA_DIR / f"{name}.txt").read_text(encoding="utf-8")
    train, test = split_corpus(strip_gutenberg(raw))
    logp, floor = build_quadgrams(train)
    return LanguageModel(name, letter_frequencies(train), logp, floor, test)