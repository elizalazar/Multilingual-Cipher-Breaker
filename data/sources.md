# Corpus Sources

| Language | Role | Title & Author | Source | Normalization Notes |
| :--- | :--- | :--- | :--- | :--- |
| English | train/test | *Alice's Adventures in Wonderland* by Lewis Carroll (`data/english.txt`) | Project Gutenberg (eBook #11) | Lowercase ASCII a-z |
| English | test | *Frankenstein; or, The modern Prometheus* by Mary Wollstonecraft Shelley (`data/english_2.txt`) | Project Gutenberg (eBook #84; Oct 1993, updated Feb 2026) | Separate book from train; lowercase ASCII a-z |
| French | train/test | *Le comte de Monte-Cristo, Tome I* by Alexandre Dumas and Auguste Maquet (`data/french.txt`) | Project Gutenberg (eBook #17989) | Strip accents/diacritics (e.g., `à`, `â`, `ç`, `é`, `è`, `ê`, `ë`, `î`, `ï`, `ô`, `ù`, `û`, `ü`) or keep per `utils.py` normalization |
| Spanish | train | *Cecilia Valdés o la Loma del Ángel* by Cirilo Villaverde (`data/spanish.txt`) | Project Gutenberg (Mar 2009; updated Jan 2021) | Strip accents/diacritics (e.g., `ñ`, `á`, `é`, `í`, `ó`, `ú`) or keep per `utils.py` normalization |
| Romanian | train | *Poezii* by Mihai Eminescu (`data/romanian.txt`) | Project Gutenberg (Feb 2011) | Strip diacritics (e.g., `ă`, `â`, `î`, `ș`, `ț`) or keep per `utils.py` normalization |
| German | train/test | *Der Prozess* by Franz Kafka (`data/german.txt`) | Project Gutenberg | Handle umlauts/eszett (e.g., `ä`, `ö`, `ü`, `ß`) per `utils.py` normalization |
| Italian | train/test | *Una Donna* by Sibilla Aleramo (`data/italian.txt`) | Project Gutenberg | Strip accents/diacritics (e.g., `à`, `è`, `é`, `ì`, `ò`, `ù`) or keep per `utils.py` normalization |
| Portuguese | train/test | *Iracema* by José Martiniano de Alencar (`data/portugese.txt`) | Project Gutenberg (Mar 2022; updated Oct 2024) | Strip accents/diacritics (e.g., `ã`, `õ`, `ç`, `á`, `é`, `í`, `ó`, `ú`, `â`, `ê`, `ô`) or keep per `utils.py` normalization |
```