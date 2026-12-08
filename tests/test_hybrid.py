import unittest
import json
import base64

from algorithms.rsa import generate_keys
from algorithms.hybrid import encrypt, decrypt


class TestHybrid(unittest.TestCase):

    # Generate RSA keys for testing
    @classmethod
    def setUpClass(cls):

        cls.private_key, cls.public_key = generate_keys()

        cls.wrong_private_key, _ = generate_keys()

    # Test normal encryption and decryption
    def test_round_trip(self):

        text = "HELLO"

        encrypted = encrypt(text, self.public_key)

        self.assertEqual(
            decrypt(encrypted, self.private_key),
            text
        )

    # Test a large message
    def test_long_message(self):

        text = "A" * 10000

        encrypted = encrypt(text, self.public_key)

        self.assertEqual(
            decrypt(encrypted, self.private_key),
            text
        )

    # Test Unicode text
    def test_unicode(self):

        text = "مرحبا بك"

        encrypted = encrypt(text, self.public_key)

        self.assertEqual(
            decrypt(encrypted, self.private_key),
            text
        )

    # Test incorrect private key
    def test_wrong_private_key(self):

        encrypted = encrypt("HELLO", self.public_key)

        with self.assertRaises(ValueError):

            decrypt(encrypted, self.wrong_private_key)

    # Test ciphertext tampering
    def test_tampering(self):

        encrypted = encrypt("HELLO", self.public_key)

        package = json.loads(encrypted)

        data = bytearray(
            base64.b64decode(package["ciphertext"])
        )

        data[0] ^= 1

        package["ciphertext"] = base64.b64encode(
            data
        ).decode("ascii")

        with self.assertRaises(ValueError):

            decrypt(
                json.dumps(package),
                self.private_key
            )

    # Test authentication tag tampering
    def test_invalid_tag(self):

        encrypted = encrypt("HELLO", self.public_key)

        package = json.loads(encrypted)

        tag = bytearray(
            base64.b64decode(package["tag"])
        )

        tag[0] ^= 1

        package["tag"] = base64.b64encode(
            tag
        ).decode("ascii")

        with self.assertRaises(ValueError):

            decrypt(
                json.dumps(package),
                self.private_key
            )

    # Test encryption randomness
    def test_randomness(self):

        first = encrypt("HELLO", self.public_key)

        second = encrypt("HELLO", self.public_key)

        self.assertNotEqual(first, second)

    # Test empty message
    def test_empty_message(self):

        with self.assertRaises(ValueError):

            encrypt("", self.public_key)

    # Test invalid JSON
    def test_invalid_json(self):

        with self.assertRaises(ValueError):

            decrypt("invalid", self.private_key)

    # Test missing package fields
    def test_missing_fields(self):

        with self.assertRaises(ValueError):

            decrypt("{}", self.private_key)


if __name__ == "__main__":

    unittest.main()