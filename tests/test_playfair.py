import unittest

from algorithms.playfair import (
    generate_matrix,
    prepare_text,
    find_position,
    transform_pair,
    encrypt,
    decrypt
)


class TestPlayfair(unittest.TestCase):

    KEY = "MONARCHY"

    # Test matrix generation
    def test_matrix(self):
        matrix = generate_matrix(self.KEY)
        self.assertEqual(matrix[0], list("MONAR"))

    # Test repeated letters
    def test_prepare_text(self):
        self.assertEqual(prepare_text("HELLO"), "HELXLO")

    # Test I and J normalization
    def test_normalization(self):
        self.assertEqual(prepare_text("JUMP"), "IUMP")

    # Test finding letter position
    def test_position(self):
        matrix = generate_matrix(self.KEY)
        self.assertEqual(find_position(matrix, "H"), (1, 1))

    # Test same row rule
    def test_same_row(self):
        matrix = generate_matrix(self.KEY)
        self.assertEqual(
            transform_pair(matrix, "M", "O", 1), "ON"
        )

    # Test same column rule
    def test_same_column(self):
        matrix = generate_matrix(self.KEY)
        self.assertEqual(
            transform_pair(matrix, "M", "C", 1), "CE"
        )

    # Test rectangle rule
    def test_rectangle(self):
        matrix = generate_matrix(self.KEY)
        self.assertEqual(
            transform_pair(matrix, "M", "B", 1), "AC"
        )

    # Test full encryption
    def test_encryption(self):
        self.assertEqual(
            encrypt("HELLO", self.KEY), "CFSUPM"
        )

    # Test full decryption
    def test_decryption(self):
        self.assertEqual(
            decrypt("CFSUPM", self.KEY), "HELXLO"
        )

    # Test second encryption example
    def test_second_example(self):
        self.assertEqual(
            encrypt("INSTRUMENTS", self.KEY),
            "GATLMZCLRQXA"
        )

    # Test invalid ciphertext length
    def test_invalid_ciphertext(self):
        with self.assertRaises(ValueError):
            decrypt("ABC", self.KEY)

    # Test invalid key
    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            generate_matrix("12345")

    # Test empty message
    def test_empty_message(self):
        with self.assertRaises(ValueError):
            encrypt("", self.KEY)


if __name__ == "__main__":
    unittest.main()