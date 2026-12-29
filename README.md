# Multilingual Cipher Breaker (WIP)

A Python cryptanalysis tool in active development that models language statistics from public-domain text to break classical ciphers without a key.

> **Status:** Work in progress. Phase 1 covers core English ciphers and crackers before expanding to multilingual corpora and benchmark charts.

## Project Structure

```text
multilingual-cipher-breaker/
├── README.md
├── LICENSE
├── requirements.txt
├── ciphers/        # caesar.py, vigenere.py, substitution.py
├── crackers/       # frequency analysis, quadgram scoring, solvers
├── data/           # public-domain language corpora (separate from test sets)
├── tests/          # pytest unit tests
└── results/        # CSV measurements and accuracy charts

## References

- **Unicode Database:** [Unicode Database Python Library](https://docs.python.org/3/library/unicodedata.html) - Imported library `utils.py`
- **Data Classes:** [Data Classes Python Library](https://docs.python.org/3/library/dataclasses.html) - Imported library `languages.py`
- **pathlib:** [pathlib Python Library](https://docs.python.org/3/library/pathlib.html) - Imported library `languages.py`
- **functools:** [functools Python Library](https://docs.python.org/3/library/functools.html) - Imported library `languages.py`
- **License:** [GNU General Public License v3.0 (GNU Project)](https://gnu.org) - see `LICENSE` for details.