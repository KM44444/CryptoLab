import unittest

from algorithms.transposition import (
    encrypt,
    decrypt,
    validate_key
)


class TestTransposition(unittest.TestCase):

    KEY = "312"

    # Test encryption with padding
    def test_encryption(self):

        self.assertEqual(
            encrypt("HELLOWORLD", self.KEY),
            "EORXLWLXHLOD"
        )

    # Test decryption
    def test_decryption(self):

        self.assertEqual(
            decrypt("EORXLWLXHLOD", self.KEY),
            "HELLOWORLDXX"
        )

    # Test encryption without padding
    def test_no_padding(self):

        self.assertEqual(
            encrypt("ABCDEF", self.KEY),
            "BECFAD"
        )

    # Test encryption and decryption
    def test_round_trip(self):

        text = "SECRET"

        encrypted = encrypt(text, self.KEY)

        self.assertEqual(
            decrypt(encrypted, self.KEY),
            text
        )

    # Test a valid key
    def test_valid_key(self):

        self.assertEqual(
            validate_key("312"),
            [3, 1, 2]
        )

    # Test duplicate numbers
    def test_duplicate_key(self):

        with self.assertRaises(ValueError):
            validate_key("112")

    # Test invalid key
    def test_invalid_key(self):

        with self.assertRaises(ValueError):
            validate_key("315")

    # Test an empty message
    def test_empty_message(self):

        with self.assertRaises(ValueError):
            encrypt("", self.KEY)

    # Test invalid ciphertext length
    def test_invalid_ciphertext(self):

        with self.assertRaises(ValueError):
            decrypt("ABCD", self.KEY)


if __name__ == "__main__":
    unittest.main()