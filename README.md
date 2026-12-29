# Caesar Cipher Cracker (CLI)

[🇬🇧 English](#english) | [🇹🇷 Türkçe](#turkce)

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
```

### Usage

Clone the repository:
```bash
git clone https://github.com/ege-ulker/caesar-cipher-cracker.git
cd caesar-cipher-cracker
```

Run via CLI:
```bash
# Encrypt text
python main.py -m encrypt -t "Hello World!" -s 5

# Decrypt text with a known key
python main.py -m decrypt -t "Mjqqt Btwqi!" -s 5

# Auto-crack without knowing the key
python main.py -m crack -t "Mjqqt Btwqi!"

# Show all 25 brute-force possibilities
python main.py -m bruteforce -t "Mjqqt Btwqi!"
```

### Running Tests
```bash
python -m unittest discover tests
```

---

<a name="turkce"></a>
## Türkçe

Sezar şifrelemesi, şifre çözme ve otomatik kriptanaliz (brute-force ve sözlük tabanlı anahtar tespiti) için geliştirilmiş hafif bir Python komut satırı (CLI) aracıdır.

### Özellikler
- **Şifreleme ve Çözme:** Büyük/küçük harf, noktalama işaretleri ve boşlukları koruyarak özel kaydırma (shift) değerlerini destekler.
- **Brute-Force Modu:** Manuel inceleme için olası tüm 25 kaydırma sonucunu listeler.
- **Otomatik Kırma (Auto-Crack) Modu:** Yaygın İngilizce ve Türkçe kelime eşleştirmesi kullanarak en olası anahtarı otomatik olarak tespit eder.
- **Sıfır Harici Bağımlılık:** Tamamen Python'ın standart kütüphaneleri (`argparse`, `unittest`) ile geliştirilmiştir.

### Proje Yapısı
```text
caesar-cipher-cracker/
├── src/
│   ├── cipher.py        # Temel şifreleme ve çözme mantığı
│   └── cracker.py       # Brute-force ve otomatik kırma motoru
├── tests/
│   └── test_cipher.py   # Birim testleri
└── main.py              # CLI giriş noktası
```

### Kullanım

Projeyi klonlayın:
```bash
git clone https://github.com/ege-ulker/caesar-cipher-cracker.git
cd caesar-cipher-cracker
```

Komut satırından çalıştırın:
```bash
# Metni şifrele
python main.py -m encrypt -t "Hello World!" -s 5

# Bilinen anahtarla şifreyi çöz
python main.py -m decrypt -t "Mjqqt Btwqi!" -s 5

# Anahtarı bilmeden otomatik kır
python main.py -m crack -t "Mjqqt Btwqi!"

# Tüm 25 brute-force olasılığını göster
python main.py -m bruteforce -t "Mjqqt Btwqi!"
```

### Testleri Çalıştırma
```bash
python -m unittest discover tests
```

---

## Author / Geliştirici
- **Ege Ülker** – [GitHub](https://github.com/ege-ulker)
