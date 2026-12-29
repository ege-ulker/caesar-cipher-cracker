from src.cipher import caesar_decrypt

# Otomatik kırma için en sık kullanılan basit kelimeler (İngilizce + Türkçe)
COMMON_WORDS = {
    "the", "and", "is", "in", "to", "of", "that", "it", "for", "you", "hello", "world",
    "ve", "bir", "bu", "da", "de", "ile", "icin", "olan", "merhaba", "dunya", "sifre"
}


def brute_force(text: str) -> list[tuple[int, str]]:
    """1'den 25'e kadar tüm olası kaydırmaları döndürür."""
    results = []
    for shift in range(1, 26):
        decrypted = caesar_decrypt(text, shift)
        results.append((shift, decrypted))
    return results


def auto_crack(text: str) -> tuple[int, str, int]:
    """
    Tüm olasılıkları tarar, bilinen kelimelere göre puanlar
    ve en olası (shift, çözülmüş_metin, skor) değerini döndürür.
    """
    best_shift = 0
    best_text = text
    best_score = -1

    for shift, candidate in brute_force(text):
        # Noktalama işaretlerini temizleyip kelimelere ayır
        words = [w.strip(".,!?;:\"'()").lower() for w in candidate.split()]
        score = sum(1 for w in words if w in COMMON_WORDS)

        if score > best_score:
            best_score = score
            best_shift = shift
            best_text = candidate

    return best_shift, best_text, best_score


if __name__ == "__main__":
    # "Hello world this is a secret message" metninin 7 birim kaydırılmış hali
    sifreli_metin = "Olssv dvysk aopz pz h zljyla tlzzhnl"

    shift, cozulmus, skor = auto_crack(sifreli_metin)
    print(f"Şifreli Metin : {sifreli_metin}")
    print(f"Bulunan Shift : {shift} (Eşleşen kelime: {skor})")
    print(f"Çözülmüş Metin: {cozulmus}")
