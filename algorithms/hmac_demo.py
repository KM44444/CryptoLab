import hashlib
import hmac
import secrets

# Generate a random secret key
def generate_key():

    return secrets.token_hex(32)

# Generate an HMAC-SHA256 authentication code
def generate_hmac(message, key):

    if not key.strip():
        raise ValueError("Secret key cannot be empty.")

    message_bytes = message.encode("utf-8")

    key_bytes = key.encode("utf-8")

    result = hmac.new(
        key_bytes,
        message_bytes,
        hashlib.sha256
    )

    return result.hexdigest()

# Verify an HMAC authentication code
def verify_hmac(message, key, received_hmac):

    expected_hmac = generate_hmac(message, key)

    return hmac.compare_digest(
        expected_hmac,
        received_hmac
    )

# Demonstrate HMAC generation and verification
if __name__ == "__main__":

    try:

        message = input("Enter message: ")

        key = input("Enter secret key: ")

        if not key.strip():

            key = generate_key()

            print("Random test key generated.")

        authentication_code = generate_hmac(
            message,
            key
        )

        print("\nOriginal message:", message)

        print("HMAC:", authentication_code)

        # Verify the original message
        print(
            "\nOriginal verification:",
            verify_hmac(
                message,
                key,
                authentication_code
            )
        )

        # Verify a modified message
        print(
            "Modified message verification:",
            verify_hmac(
                message + "X",
                key,
                authentication_code
            )
        )

        # Verify using a wrong key
        print(
            "Wrong key verification:",
            verify_hmac(
                message,
                key + "X",
                authentication_code
            )
        )

    except ValueError as error:

        print("Error:", error)