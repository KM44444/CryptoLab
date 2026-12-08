import pyotp
import time
import base64
import binascii

# Generate a random Base32 secret
def generate_secret():

    return pyotp.random_base32()

# Validate the Base32 secret
def validate_secret(secret):

    secret = secret.strip().upper()

    if not secret:
        raise ValueError("Secret cannot be empty.")

    try:

        padding = "=" * (-len(secret) % 8)

        decoded = base64.b32decode(
            secret + padding
        )

    except (ValueError, binascii.Error):

        raise ValueError("Invalid Base32 secret.")

    if len(decoded) < 16:

        raise ValueError(
            "Secret must contain at least 128 bits."
        )

    return secret

# Generate a time-based OTP
def generate_otp(secret, timestamp=None):

    secret = validate_secret(secret)

    totp = pyotp.TOTP(
        secret,
        digits=6,
        interval=30
    )

    if timestamp is None:

        timestamp = time.time()

    return totp.at(int(timestamp))

# Verify a time-based OTP
def verify_otp(secret, code, timestamp=None):

    secret = validate_secret(secret)

    if len(code) != 6:

        return False

    if not code.isascii() or not code.isdigit():

        return False

    totp = pyotp.TOTP(
        secret,
        digits=6,
        interval=30
    )

    if timestamp is None:

        timestamp = time.time()

    return totp.verify(
        code,
        for_time=int(timestamp),
        valid_window=0
    )

# Calculate remaining OTP validity time
def remaining_time(timestamp=None):

    if timestamp is None:

        timestamp = time.time()

    return 30 - (int(timestamp) % 30)

# Demonstrate OTP generation and verification
if __name__ == "__main__":

    try:

        secret = generate_secret()

        now = int(time.time())

        code = generate_otp(secret, now)

        wrong_code = f"{(int(code) + 1) % 1000000:06d}"

        expired_code = generate_otp(
            secret,
            now - 30
        )

        print("Test secret generated.")

        print("Current OTP:", code)

        print(
            "Remaining time:",
            remaining_time(now),
            "seconds"
        )

        print(
            "\nValid OTP:",
            verify_otp(secret, code, now)
        )

        print(
            "Invalid OTP:",
            verify_otp(secret, wrong_code, now)
        )

        print(
            "Expired OTP:",
            verify_otp(secret, expired_code, now)
        )

        user_code = input("\nEnter OTP: ")

        print(
            "Verification result:",
            verify_otp(secret, user_code)
        )

    except ValueError as error:

        print("Error:", error)