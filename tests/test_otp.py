import unittest

from algorithms.otp import (
    generate_secret,
    validate_secret,
    generate_otp,
    verify_otp,
    remaining_time
)


class TestOTP(unittest.TestCase):

    # Public educational test secret
    SECRET = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"

    TIME = 59

    # Test random secret generation
    def test_secret_generation(self):

        secret = generate_secret()

        self.assertEqual(len(secret), 32)

    # Test OTP length
    def test_otp_length(self):

        code = generate_otp(self.SECRET, self.TIME)

        self.assertEqual(len(code), 6)

    # Test numeric OTP
    def test_numeric_otp(self):

        code = generate_otp(self.SECRET, self.TIME)

        self.assertTrue(code.isdigit())

    # Test known TOTP result
    def test_known_otp(self):

        self.assertEqual(
            generate_otp(self.SECRET, self.TIME),
            "287082"
        )

    # Test correct OTP
    def test_valid_otp(self):

        code = generate_otp(self.SECRET, self.TIME)

        self.assertTrue(
            verify_otp(
                self.SECRET,
                code,
                self.TIME
            )
        )

    # Test incorrect OTP
    def test_invalid_otp(self):

        self.assertFalse(
            verify_otp(
                self.SECRET,
                "287083",
                self.TIME
            )
        )

    # Test expired OTP
    def test_expired_otp(self):

        code = generate_otp(self.SECRET, self.TIME)

        self.assertFalse(
            verify_otp(
                self.SECRET,
                code,
                self.TIME + 30
            )
        )

    # Test invalid OTP format
    def test_invalid_format(self):

        self.assertFalse(
            verify_otp(
                self.SECRET,
                "ABCDEF",
                self.TIME
            )
        )

    # Test empty secret
    def test_empty_secret(self):

        with self.assertRaises(ValueError):

            validate_secret("")

    # Test remaining time
    def test_remaining_time(self):

        self.assertEqual(
            remaining_time(59),
            1
        )


if __name__ == "__main__":

    unittest.main()