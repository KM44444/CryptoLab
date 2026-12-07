ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# Validate the substitution key
def validate_key(key):

    key = key.upper()

    if len(key) != 26:
        raise ValueError("Key must contain 26 letters.")

    if set(key) != set(ALPHABET):
        raise ValueError("Key must contain all English letters exactly once.")

    return key

# Encrypt a message using Monoalphabetic Cipher
def encrypt(text, key):

    key = validate_key(key)

    result = ""

    for char in text:

        if "A" <= char <= "Z":

            position = ALPHABET.index(char)
            result += key[position]

        elif "a" <= char <= "z":

            position = ALPHABET.index(char.upper())
            result += key[position].lower()

        else:
            result += char

    return result

# Decrypt a message using Monoalphabetic Cipher
def decrypt(text, key):

    key = validate_key(key)

    result = ""

    for char in text:

        if "A" <= char <= "Z":

            position = key.index(char)
            result += ALPHABET[position]

        elif "a" <= char <= "z":

            position = key.index(char.upper())
            result += ALPHABET[position].lower()

        else:
            result += char

    return result

# Test the algorithm and handle invalid inputs
if __name__ == "__main__":

    try:

        text = input("Enter plaintext: ")
        key = input("Enter substitution key: ")

        if not text.strip():
            raise ValueError("Message cannot be empty.")

        encrypted = encrypt(text, key)
        decrypted = decrypt(encrypted, key)

        print("Plaintext:", text)
        print("Ciphertext:", encrypted)
        print("Recovered plaintext:", decrypted)

    except ValueError as error:

        print("Error:", error)