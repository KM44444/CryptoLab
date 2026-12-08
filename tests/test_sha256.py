import unittest

from algorithms.sha256 import (
    generate_hash,
    compare_hashes
)


class TestSHA256(unittest.TestCase):

    # Test a known SHA-256 result
    def test_known_hash(self):

        self.assertEqual(
            generate_hash("hello"),
            "2cf24dba5fb0a30e26e83b2ac5b9e29e1"
            "b161e5c1fa7425e73043362938b9824"
        )

    # Test SHA-256 output length
    def test_hash_length(self):

        self.assertEqual(
            len(generate_hash("HELLO")),
            64
        )

    # Test identical inputs
    def test_same_input(self):

        self.assertEqual(
            generate_hash("HELLO"),
            generate_hash("HELLO")
        )

    # Test different inputs
    def test_different_input(self):

        self.assertNotEqual(
            generate_hash("hello"),
            generate_hash("Hello")
        )

    # Test empty input
    def test_empty_input(self):

        self.assertEqual(
            generate_hash(""),
            "e3b0c44298fc1c149afbf4c8996fb924"
            "27ae41e4649b934ca495991b7852b855"
        )

    # Test Unicode input
    def test_unicode(self):

        self.assertEqual(
            len(generate_hash("مرحبا")),
            64
        )

    # Test zero difference
    def test_zero_difference(self):

        result = compare_hashes("HELLO", "HELLO")

        self.assertEqual(result["changed_bits"], 0)

        self.assertEqual(result["percentage"], 0)

    # Test avalanche effect
    def test_avalanche_effect(self):

        result = compare_hashes("hello", "Hello")

        self.assertGreater(result["changed_bits"], 0)

        self.assertLessEqual(result["changed_bits"], 256)

        self.assertEqual(
            result["percentage"],
            result["changed_bits"] / 256 * 100
        )


if __name__ == "__main__":

    unittest.main()