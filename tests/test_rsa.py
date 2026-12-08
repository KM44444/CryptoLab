import unittest

from Crypto.PublicKey import RSA

from algorithms.rsa import (
    generate_keys,
    encrypt,
    decrypt
)


class TestRSA(unittest.TestCase):

    # Generate keys once for all tests
    @classmethod
    def setUpClass(cls):

        cls.private_key, cls.public_key = generate_keys()

        cls.wrong_private_key, _ = generate_keys()

    # Test RSA key size
    def test_key_size(self):

        key = RSA.import_key(self.public_key)

        self.assertEqual(key.size_in_bits(), 2048)

    # Test public key
    def test_public_key(self):

        key = RSA.import_key(self.public_key)

        self.assertFalse(key.has_private())

    # Test private key
    def test_private_key(self):

        key = RSA.import_key(self.private_key)

        self.assertTrue(key.has_private())

    # Test normal encryption and decryption
    def test_round_trip(self):

        text = "HELLO"

        encrypted = encrypt(text, self.public_key)

        self.assertEqual(
            decrypt(encrypted, self.private_key),
            text
        )

    # Test Unicode text
    def test_unicode(self):

        text = "مرحبا"

        encrypted = encrypt(text, self.public_key)

        self.assertEqual(
            decrypt(encrypted, self.private_key),
            text
        )

    # Test OAEP randomness
    def test_random_ciphertext(self):

        first = encrypt("HELLO", self.public_key)

        second = encrypt("HELLO", self.public_key)

        self.assertNotEqual(first, second)

    # Test wrong private key
    def test_wrong_private_key(self):

        encrypted = encrypt("HELLO", self.public_key)

        with self.assertRaises(ValueError):

            decrypt(encrypted, self.wrong_private_key)

    # Test decryption using public key
    def test_public_key_decryption(self):

        encrypted = encrypt("HELLO", self.public_key)

        with self.assertRaises(ValueError):

            decrypt(encrypted, self.public_key)

    # Test oversized message
    def test_long_message(self):

        with self.assertRaises(ValueError):

            encrypt("A" * 191, self.public_key)

    # Test empty message
    def test_empty_message(self):

        with self.assertRaises(ValueError):

            encrypt("", self.public_key)


if __name__ == "__main__":

    unittest.main()