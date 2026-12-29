import argparse
from src.cipher import caesar_encrypt, caesar_decrypt
from src.cracker import brute_force, auto_crack


def main():
    parser = argparse.ArgumentParser(
        description="Caesar Cipher Encryption, Decryption & Cryptanalysis Tool"
    )

    parser.add_argument(
        "-m", "--mode",
        choices=["encrypt", "decrypt", "bruteforce", "crack"],
        required=True,
        help="Çalışma modu: encrypt, decrypt, bruteforce veya crack"
    )
    parser.add_argument(
        "-t", "--text",
        type=str,
        required=True,
        help="İşlem yapılacak metin"
    )
    parser.add_argument(
        "-s", "--shift",
        type=int,
        help="Kaydırma miktarı (encrypt ve decrypt modları için zorunlu)"
    )

    args = parser.parse_args()

    if args.mode in ["encrypt", "decrypt"] and args.shift is None:
        parser.error(f"--mode {args.mode} için --shift (-s) parametresi zorunludur.")

    if args.mode == "encrypt":
        result = caesar_encrypt(args.text, args.shift)
        print(f"[+] Şifrelenmiş Metin: {result}")

    elif args.mode == "decrypt":
        result = caesar_decrypt(args.text, args.shift)
        print(f"[+] Çözülmüş Metin: {result}")

    elif args.mode == "bruteforce":
        print("[*] Brute-Force sonuçları:\n")
        for shift, candidate in brute_force(args.text):
            print(f"Shift {shift:2d}: {candidate}")

    elif args.mode == "crack":
        shift, text, score = auto_crack(args.text)
        print(f"[+] En Olası Shift : {shift} (Eşleşen kelime skoru: {score})")
        print(f"[+] Çözülmüş Metin : {text}")


if __name__ == "__main__":
    main()
