from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


# Validate the AES key
def validate_key(key):

    key_bytes = key.encode("utf-8")

    if len(key_bytes) != 16:
        raise ValueError("AES-128 key must be exactly 16 bytes.")

    return key_bytes

# Encrypt plaintext using AES-GCM
def encrypt(text, key):

    key_bytes = validate_key(key)

    nonce = get_random_bytes(12)

    cipher = AES.new(
        key_bytes,
        AES.MODE_GCM,
        nonce=nonce
    )

    plaintext = text.encode("utf-8")

    ciphertext, tag = cipher.encrypt_and_digest(plaintext)

    encrypted_data = nonce + tag + ciphertext

    return encrypted_data.hex().upper()

# Decrypt ciphertext using AES-GCM
def decrypt(text, key):

    key_bytes = validate_key(key)

    encrypted_data = bytes.fromhex(text)

    if len(encrypted_data) < 28:
        raise ValueError("Invalid encrypted data.")

    nonce = encrypted_data[:12]

    tag = encrypted_data[12:28]

    ciphertext = encrypted_data[28:]

    cipher = AES.new(
        key_bytes,
        AES.MODE_GCM,
        nonce=nonce
    )

    plaintext = cipher.decrypt_and_verify(
        ciphertext,
        tag
    )

    return plaintext.decode("utf-8")

# Demonstrate AES encryption and decryption
if __name__ == "__main__":

    try:

        text = input("Enter plaintext: ")

        key = input("Enter 16-byte key: ")

        encrypted = encrypt(text, key)

        decrypted = decrypt(encrypted, key)

        print("\nPlaintext:", text)

        print("Ciphertext:", encrypted)

        print("Recovered plaintext:", decrypted)

    except ValueError as error:

        print("Error:", error)


if __name__ == "__main__":
    key = "1234567890ABCDEF"

    encrypted = encrypt("HELLO", key)

    tampered = (
        encrypted[:-2]
        + ("00" if encrypted[-2:] != "00" else "01")
    )

    try:
        decrypted = decrypt(tampered, key)
        print("Decrypted:", decrypted)

    except ValueError:
        print("Tampering detected!")