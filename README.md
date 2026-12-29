# Caesar Cipher Cracker (CLI)

[🇬🇧 English](#english) | [🇹🇷 Türkçe](#türkçe)

---

## English

A lightweight Python command-line tool for Caesar cipher encryption, decryption, and automated cryptanalysis (brute-force and dictionary-based key detection).

### Features
- **Encrypt & Decrypt:** Supports custom shift values while preserving case, punctuation, and spaces.
- **Brute-Force Mode:** Lists all 25 possible shifts for manual inspection.
- **Auto-Crack Mode:** Automatically identifies the most likely shift key using common English and Turkish word matching.
- **Zero External Dependencies:** Built entirely with Python's standard library (`argparse`, `unittest`).

### Project Structure
```text
caesar-cipher-cracker/
├── src/
│   ├── cipher.py        # Core encryption & decryption logic
│   └── cracker.py       # Brute-force & automated cracking engine
├── tests/
│   └── test_cipher.py   # Unit tests
└── main.py              # CLI entry point
