# Validate the transposition key
def validate_key(key):

    if not 2 <= len(key) <= 9:
        raise ValueError("Key length must be between 2 and 9.")

    expected = set("123456789"[:len(key)])

    if set(key) != expected:
        raise ValueError("Key must contain unique sequential digits.")

    return [int(char) for char in key]

# Encrypt plaintext using Columnar Transposition
def encrypt(text, key):

    key = validate_key(key)

    if not text.strip():
        raise ValueError("Message cannot be empty.")

    columns = len(key)

    # Add padding to complete the final row
    while len(text) % columns != 0:
        text += "X"

    # Create the matrix
    matrix = []

    for i in range(0, len(text), columns):
        matrix.append(text[i:i + columns])

    result = ""

    # Read columns in key order
    for number in range(1, columns + 1):

        column_index = key.index(number)

        for row in matrix:
            result += row[column_index]

    return result

# Decrypt ciphertext using Columnar Transposition
def decrypt(text, key):

    key = validate_key(key)

    columns = len(key)

    if not text:
        raise ValueError("Ciphertext cannot be empty.")

    if len(text) % columns != 0:
        raise ValueError("Invalid ciphertext length.")

    rows = len(text) // columns

    # Create an empty matrix
    matrix = [
        [""] * columns
        for _ in range(rows)
    ]

    position = 0

    # Restore the original columns
    for number in range(1, columns + 1):

        column_index = key.index(number)

        for row in range(rows):

            matrix[row][column_index] = text[position]

            position += 1

    result = ""

    # Read the matrix row by row
    for row in matrix:
        result += "".join(row)

    return result

# Demonstrate encryption and decryption
if __name__ == "__main__":

    try:

        text = input("Enter plaintext: ")
        key = input("Enter key: ")

        encrypted = encrypt(text, key)

        decrypted = decrypt(encrypted, key)

        print("\nPlaintext:", text)
        print("Key:", key)
        print("Ciphertext:", encrypted)
        print("Recovered padded plaintext:", decrypted)

    except ValueError as error:

        print("Error:", error)