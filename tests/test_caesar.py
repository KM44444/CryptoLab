import unittest

from algorithms.caesar import encrypt, decrypt


class TestCaesar(unittest.TestCase):

    # Test normal encryption
    def test_encryption(self):
        self.assertEqual(encrypt("HELLO", 3), "KHOOR")

    # Test normal decryption
    def test_decryption(self):
        self.assertEqual(decrypt("KHOOR", 3), "HELLO")

    # Test alphabet wrap-around
    def test_wrap_around(self):
        self.assertEqual(encrypt("XYZ", 4), "BCD")

    # Test lowercase letters
    def test_lowercase(self):
        self.assertEqual(encrypt("hello", 3), "khoor")

    # Test numbers and punctuation
    def test_special_characters(self):
        self.assertEqual(
            encrypt("Hello123!", 3),
            "Khoor123!"
        )


if __name__ == "__main__":
    unittest.main()