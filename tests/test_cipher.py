import unittest
from src.cipher import caesar_encrypt, caesar_decrypt
from src.cracker import auto_crack


class TestCaesarCipher(unittest.TestCase):
    def test_encrypt_basic(self):
        self.assertEqual(caesar_encrypt("Hello World!", 3), "Khoor Zruog!")

    def test_decrypt_basic(self):
        self.assertEqual(caesar_decrypt("Khoor Zruog!", 3), "Hello World!")

    def test_wrap_around(self):
        # Z'den sonra A'ya dönme (mod 26) testi
        self.assertEqual(caesar_encrypt("xyz XYZ", 3), "abc ABC")

    def test_auto_crack(self):
        encrypted = caesar_encrypt("Hello world this is a test", 7)
        shift, text, score = auto_crack(encrypted)
        self.assertEqual(shift, 7)
        self.assertEqual(text, "Hello world this is a test")
        self.assertGreater(score, 0)


if __name__ == "__main__":
    unittest.main()
