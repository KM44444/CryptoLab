import unittest

from algorithms.hmac_demo import (
    generate_key,
    generate_hmac,
    verify_hmac
)


class TestHMAC(unittest.TestCase):

    KEY = "TestKey123"

    MESSAGE = "HELLO"

    # Test HMAC output length
    def test_hmac_length(self):

        result = generate_hmac(
            self.MESSAGE,
            self.KEY
        )

        self.assertEqual(len(result), 64)

    # Test known HMAC result
    def test_known_hmac(self):

        self.assertEqual(
            generate_hmac(
                "The quick brown fox jumps over the lazy dog",
                "key"
            ),
            "f7bc83f430538424b13298e6aa6fb143"
            "ef4d59a14946175997479dbc2d1a3cd8"
        )

    # Test successful verification
    def test_valid_verification(self):

        code = generate_hmac(
            self.MESSAGE,
            self.KEY
        )

        self.assertTrue(
            verify_hmac(
                self.MESSAGE,
                self.KEY,
                code
            )
        )

    # Test a modified message
    def test_modified_message(self):

        code = generate_hmac(
            self.MESSAGE,
            self.KEY
        )

        self.assertFalse(
            verify_hmac(
                "HELLOX",
                self.KEY,
                code
            )
        )

    # Test an incorrect key
    def test_wrong_key(self):

        code = generate_hmac(
            self.MESSAGE,
            self.KEY
        )

        self.assertFalse(
            verify_hmac(
                self.MESSAGE,
                "WrongKey",
                code
            )
        )

    # Test a modified HMAC
    def test_modified_hmac(self):

        self.assertFalse(
            verify_hmac(
                self.MESSAGE,
                self.KEY,
                "0" * 64
            )
        )

    # Test empty secret key
    def test_empty_key(self):

        with self.assertRaises(ValueError):

            generate_hmac("HELLO", "")

    # Test Unicode message
    def test_unicode(self):

        message = "مرحبا"

        code = generate_hmac(
            message,
            self.KEY
        )

        self.assertTrue(
            verify_hmac(
                message,
                self.KEY,
                code
            )
        )

    # Test random key generation
    def test_random_key(self):

        key1 = generate_key()

        key2 = generate_key()

        self.assertEqual(len(key1), 64)

        self.assertNotEqual(key1, key2)


if __name__ == "__main__":

    unittest.main()