# Encrypt a message using Caesar Cipher
def encrypt(text, key):
    result = ""

    for char in text:

        if "A" <= char <= "Z":
            position = ord(char) - ord("A")
            new_position = (position + key) % 26
            result += chr(new_position + ord("A"))

        elif "a" <= char <= "z":
            position = ord(char) - ord("a")
            new_position = (position + key) % 26
            result += chr(new_position + ord("a"))

        else:
            result += char

    return result

# Decrypt a message using Caesar Cipher
def decrypt(text, key):
    return encrypt(text, -key)

# Test Caesar Cipher
# Test Caesar Cipher and handle invalid inputs
if __name__ == "__main__":

    try:
        text = input("Enter plaintext: ")
        key = int(input("Enter key: "))

        if not text.strip():
            raise ValueError("Message cannot be empty.")

        if not 1 <= key <= 25:
            raise ValueError("Key must be between 1 and 25.")

        encrypted = encrypt(text, key)
        decrypted = decrypt(encrypted, key)

        print("Plaintext:", text)
        print("Ciphertext:", encrypted)
        print("Recovered plaintext:", decrypted)

    except ValueError as error:
        print("Error:", error)