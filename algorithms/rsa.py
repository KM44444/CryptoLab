import base64

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Hash import SHA256


# Generate an RSA public and private key pair
def generate_keys():

    key = RSA.generate(2048)

    private_key = key.export_key()

    public_key = key.publickey().export_key()

    return private_key, public_key


# Encrypt plaintext using RSA-OAEP
def encrypt(text, public_key):

    if not text.strip():
        raise ValueError("Message cannot be empty.")

    key = RSA.import_key(public_key)

    text_bytes = text.encode("utf-8")

    max_length = (
        key.size_in_bytes()
        - 2 * SHA256.digest_size
        - 2
    )

    if len(text_bytes) > max_length:
        raise ValueError(
            f"Message is too long. Maximum is {max_length} bytes."
        )

    cipher = PKCS1_OAEP.new(
        key,
        hashAlgo=SHA256
    )

    ciphertext = cipher.encrypt(text_bytes)

    return base64.b64encode(ciphertext).decode("ascii")

# Decrypt ciphertext using RSA-OAEP
def decrypt(text, private_key):

    if not text.strip():
        raise ValueError("Ciphertext cannot be empty.")

    key = RSA.import_key(private_key)

    if not key.has_private():
        raise ValueError("A private key is required.")

    ciphertext = base64.b64decode(
        text,
        validate=True
    )

    cipher = PKCS1_OAEP.new(
        key,
        hashAlgo=SHA256
    )

    plaintext = cipher.decrypt(ciphertext)

    return plaintext.decode("utf-8")

# Demonstrate RSA encryption and decryption
if __name__ == "__main__":

    try:

        print("Generating RSA key pair...")

        private_key, public_key = generate_keys()

        print("RSA keys generated successfully.")

        text = input("Enter plaintext: ")

        encrypted = encrypt(text, public_key)

        decrypted = decrypt(encrypted, private_key)

        print("\nPlaintext:", text)

        print("Ciphertext:", encrypted)

        print("Recovered plaintext:", decrypted)

    except (ValueError, TypeError) as error:

        print("Error:", error)