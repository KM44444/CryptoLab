import unittest

from Crypto.Cipher import DES

from algorithms.des import encrypt, decrypt, validate_key


class TestDES(unittest.TestCase):

    KEY = "12345678"

    # Test DES against a known answer
    def test_known_answer(self):

        key = bytes.fromhex("133457799BBCDFF1")
        plaintext = bytes.fromhex("0123456789ABCDEF")

        cipher = DES.new(key, DES.MODE_ECB)

        result = cipher.encrypt(plaintext)

        self.assertEqual(
            result.hex().upper(),
            "85E813540F0AB405"
        )

    # Test encryption and decryption
    def test_round_trip(self):

        text = "HELLO"
        encrypted = encrypt(text, self.KEY)

        self.assertEqual(
            decrypt(encrypted, self.KEY),
            text
        )

    # Test a long message
    def test_long_message(self):

        text = "Hello World! 123456789"
        encrypted = encrypt(text, self.KEY)

        self.assertEqual(
            decrypt(encrypted, self.KEY),
            text
        )

    # Test Unicode characters
    def test_unicode(self):

        text = "مرحبا"
        encrypted = encrypt(text, self.KEY)

        self.assertEqual(
            decrypt(encrypted, self.KEY),
            text
        )

    # Test invalid key
    def test_invalid_key(self):

        with self.assertRaises(ValueError):
            validate_key("123")

    # Test empty message
    def test_empty_message(self):

        with self.assertRaises(ValueError):
            encrypt("", self.KEY)

    # Test random IV
    def test_random_iv(self):

        first = encrypt("HELLO", self.KEY)
        second = encrypt("HELLO", self.KEY)

        self.assertNotEqual(first, second)

    # Test invalid ciphertext
    def test_invalid_ciphertext(self):

        with self.assertRaises(ValueError):
            decrypt("ABC", self.KEY)


if __name__ == "__main__":
    unittest.main()