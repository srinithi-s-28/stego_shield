import unittest
from src.crypto import encrypt, decrypt

class CryptoTests(unittest.TestCase):
    def test_roundtrip(self):
        blob = encrypt(b"hello", "test-password")
        self.assertEqual(decrypt(blob, "test-password"), b"hello")
    def test_wrong_password(self):
        blob = encrypt(b"hello", "test-password")
        with self.assertRaises(ValueError):
            decrypt(blob, "wrong-password")

if __name__ == "__main__": unittest.main()
