import unittest

from algorithms.monoalphabetic import encrypt, decrypt, validate_key


class TestMonoalphabetic(unittest.TestCase):

    KEY = "QWERTYUIOPASDFGHJKLZXCVBNM"

    # Test encryption
    def test_encryption(self):
        self.assertEqual(encrypt("HELLO", self.KEY), "ITSSG")

    # Test decryption
    def test_decryption(self):
        self.assertEqual(decrypt("ITSSG", self.KEY), "HELLO")

    # Test lowercase letters
    def test_lowercase(self):
        self.assertEqual(encrypt("cat", self.KEY), "eqz")

    # Test numbers and punctuation
    def test_special_characters(self):
        self.assertEqual(encrypt("CAT123!", self.KEY), "EQZ123!")

    # Test invalid key length
    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            validate_key("ABC")

    # Test duplicate letters
    def test_duplicate_letters(self):
        with self.assertRaises(ValueError):
            validate_key("ABCDEFGHIJKLMNOPQRSTUVWXYA")

    # Test valid key
    def test_valid_key(self):
        self.assertEqual(validate_key(self.KEY), self.KEY)


if __name__ == "__main__":
    unittest.main()