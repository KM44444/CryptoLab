import base64
import json

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes

# Convert bytes into a Base64 string
def encode_data(data):

    return base64.b64encode(data).decode("ascii")


# Convert a Base64 string back into bytes
def decode_data(data):

    return base64.b64decode(data, validate=True)

# Encrypt data using AES-GCM and RSA-OAEP
def encrypt(text, public_key):

    if not text.strip():
        raise ValueError("Message cannot be empty.")

    # Generate a random 256-bit AES key
    aes_key = get_random_bytes(32)

    # Generate a random GCM nonce
    nonce = get_random_bytes(12)

    # Create AES-GCM cipher
    aes_cipher = AES.new(
        aes_key,
        AES.MODE_GCM,
        nonce=nonce
    )

    # Encrypt the message
    ciphertext, tag = aes_cipher.encrypt_and_digest(
        text.encode("utf-8")
    )

    # Import the RSA public key
    rsa_key = RSA.import_key(public_key).publickey()

    # Create RSA-OAEP cipher
    rsa_cipher = PKCS1_OAEP.new(
        rsa_key,
        hashAlgo=SHA256
    )

    # Encrypt the AES key using RSA
    encrypted_key = rsa_cipher.encrypt(aes_key)

    # Package all encrypted components
    package = {
        "encrypted_key": encode_data(encrypted_key),
        "nonce": encode_data(nonce),
        "tag": encode_data(tag),
        "ciphertext": encode_data(ciphertext)
    }

    return json.dumps(package)

# Decrypt data using RSA-OAEP and AES-GCM
def decrypt(text, private_key):

    if not text.strip():
        raise ValueError("Encrypted package cannot be empty.")

    # Read the encrypted package
    package = json.loads(text)

    if not isinstance(package, dict):
        raise ValueError("Invalid encrypted package.")

    required_fields = {
        "encrypted_key",
        "nonce",
        "tag",
        "ciphertext"
    }

    if not required_fields.issubset(package):
        raise ValueError("Encrypted package is incomplete.")

    if not all(
        isinstance(package[field], str)
        for field in required_fields
    ):
        raise ValueError("Invalid package fields.")

    # Decode all components
    encrypted_key = decode_data(package["encrypted_key"])
    nonce = decode_data(package["nonce"])
    tag = decode_data(package["tag"])
    ciphertext = decode_data(package["ciphertext"])

    # Import the RSA private key
    rsa_key = RSA.import_key(private_key)

    if not rsa_key.has_private():
        raise ValueError("A private key is required.")

    # Recover the AES key using RSA
    rsa_cipher = PKCS1_OAEP.new(
        rsa_key,
        hashAlgo=SHA256
    )

    aes_key = rsa_cipher.decrypt(encrypted_key)

    if len(aes_key) != 32:
        raise ValueError("Invalid AES key size.")

    if len(nonce) != 12 or len(tag) != 16:
        raise ValueError("Invalid nonce or tag size.")

    # Create AES-GCM cipher
    aes_cipher = AES.new(
        aes_key,
        AES.MODE_GCM,
        nonce=nonce
    )

    # Decrypt and verify the message
    plaintext = aes_cipher.decrypt_and_verify(
        ciphertext,
        tag
    )

    return plaintext.decode("utf-8")

# Demonstrate hybrid encryption
if __name__ == "__main__":

    try:

        print("Generating RSA keys...")

        key = RSA.generate(2048)

        private_key = key.export_key()
        public_key = key.publickey().export_key()

        print("RSA keys generated successfully.")

        text = input("Enter plaintext: ")

        encrypted = encrypt(text, public_key)

        decrypted = decrypt(encrypted, private_key)

        print("\nPlaintext:", text)

        print("\nEncrypted package:")

        print(json.dumps(
            json.loads(encrypted),
            indent=4
        ))

        print("\nRecovered plaintext:", decrypted)

    except (ValueError, TypeError) as error:

        print("Error:", error)