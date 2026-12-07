import unittest

from algorithms.aes import encrypt, decrypt, validate_key


class TestAES(unittest.TestCase):

    KEY = "1234567890ABCDEF"

    # Test normal encryption and decryption
    def test_round_trip(self):

        text = "HELLO"

        encrypted = encrypt(text, self.KEY)

        self.assertEqual(
            decrypt(encrypted, self.KEY),
            text
        )

    # Test long messages
    def test_long_message(self):

        text = "Hello World! This is an AES test."

        encrypted = encrypt(text, self.KEY)

        self.assertEqual(
            decrypt(encrypted, self.KEY),
            text
        )

    # Test Unicode characters
    def test_unicode(self):

        text = "مرحبا بك"

        encrypted = encrypt(text, self.KEY)

        self.assertEqual(
            decrypt(encrypted, self.KEY),
            text
        )

    # Test empty plaintext
    def test_empty_message(self):

        text = ""

        encrypted = encrypt(text, self.KEY)

        self.assertEqual(
            decrypt(encrypted, self.KEY),
            text
        )

    # Test invalid key
    def test_invalid_key(self):

        with self.assertRaises(ValueError):
            validate_key("123456")

    # Test random nonce
    def test_random_nonce(self):

        first = encrypt("HELLO", self.KEY)

        second = encrypt("HELLO", self.KEY)

        self.assertNotEqual(first, second)

    # Test tampered ciphertext
    def test_tampering(self):

        encrypted = encrypt("HELLO", self.KEY)

        tampered = (
            encrypted[:-2]
            + ("00" if encrypted[-2:] != "00" else "01")
        )

        with self.assertRaises(ValueError):
            decrypt(tampered, self.KEY)

    # Test invalid ciphertext
    def test_invalid_ciphertext(self):

        with self.assertRaises(ValueError):
            decrypt("ABC", self.KEY)


if __name__ == "__main__":
    unittest.main()