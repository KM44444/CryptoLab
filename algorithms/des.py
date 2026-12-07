from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

# Validate the DES key
def validate_key(key):

    key_bytes = key.encode("utf-8")

    if len(key_bytes) != 8:
        raise ValueError("DES key must be exactly 8 bytes.")

    return key_bytes

# Encrypt plaintext using DES-CBC
def encrypt(text, key):

    if not text.strip():
        raise ValueError("Message cannot be empty.")

    key_bytes = validate_key(key)

    iv = get_random_bytes(8)

    cipher = DES.new(
        key_bytes,
        DES.MODE_CBC,
        iv
    )

    text_bytes = text.encode("utf-8")

    padded_text = pad(text_bytes, DES.block_size)

    ciphertext = cipher.encrypt(padded_text)

    return (iv + ciphertext).hex().upper()

# Decrypt ciphertext using DES-CBC
def decrypt(text, key):

    key_bytes = validate_key(key)

    encrypted_data = bytes.fromhex(text)

    if len(encrypted_data) < 16:
        raise ValueError("Invalid ciphertext length.")

    if len(encrypted_data) % 8 != 0:
        raise ValueError("Invalid ciphertext block size.")

    iv = encrypted_data[:8]

    ciphertext = encrypted_data[8:]

    cipher = DES.new(
        key_bytes,
        DES.MODE_CBC,
        iv
    )

    decrypted = cipher.decrypt(ciphertext)

    original_text = unpad(decrypted, DES.block_size)

    return original_text.decode("utf-8")

# Demonstrate DES encryption and decryption
if __name__ == "__main__":

    try:

        text = input("Enter plaintext: ")
        key = input("Enter 8-byte key: ")

        encrypted = encrypt(text, key)
        decrypted = decrypt(encrypted, key)

        print("\nPlaintext:", text)
        print("Ciphertext:", encrypted)
        print("Recovered plaintext:", decrypted)

    except ValueError as error:

        print("Error:", error)