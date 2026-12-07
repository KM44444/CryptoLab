# English alphabet without J
ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


# Generate the 5x5 Playfair matrix
def generate_matrix(key):

    key = key.upper().replace("J", "I")

    if not any(char in ALPHABET for char in key):
        raise ValueError("Key must contain English letters.")
    
    letters = []

    for char in key + ALPHABET:

        if char in ALPHABET and char not in letters:
            letters.append(char)

    matrix = []

    for i in range(0, 25, 5):
        matrix.append(letters[i:i + 5])

    return matrix


# Prepare plaintext for Playfair encryption
def prepare_text(text):

    text = text.upper().replace("J", "I")

    text = "".join(char for char in text if char in ALPHABET)

    result = ""
    i = 0

    while i < len(text):

        first = text[i]

        if i + 1 >= len(text):

            filler = "Q" if first == "X" else "X"
            result += first + filler
            i += 1

        elif first == text[i + 1]:

            filler = "Q" if first == "X" else "X"
            result += first + filler
            i += 1

        else:

            result += first + text[i + 1]
            i += 2

    return result

# Find the row and column of a letter
def find_position(matrix, char):

    for row in range(5):

        for col in range(5):

            if matrix[row][col] == char:
                return row, col

    raise ValueError("Letter not found in matrix.")

# Apply Playfair rules to a pair of letters
def transform_pair(matrix, first, second, direction):

    r1, c1 = find_position(matrix, first)
    r2, c2 = find_position(matrix, second)

    # Rule 1: Same row
    if r1 == r2:

        return (
            matrix[r1][(c1 + direction) % 5]
            + matrix[r2][(c2 + direction) % 5]
        )

    # Rule 2: Same column
    elif c1 == c2:

        return (
            matrix[(r1 + direction) % 5][c1]
            + matrix[(r2 + direction) % 5][c2]
        )

    # Rule 3: Rectangle
    else:

        return matrix[r1][c2] + matrix[r2][c1]


# Encrypt plaintext using Playfair Cipher
def encrypt(text, key):

    matrix = generate_matrix(key)
    text = prepare_text(text)

    if not text:
        raise ValueError("Message must contain English letters.")

    result = ""

    for i in range(0, len(text), 2):

        result += transform_pair(
            matrix,
            text[i],
            text[i + 1],
            1
        )

    return result

# Decrypt ciphertext using Playfair Cipher
def decrypt(text, key):

    matrix = generate_matrix(key)
    text = text.upper()

    if not text:
        raise ValueError("Ciphertext cannot be empty.")

    if any(char not in ALPHABET for char in text):
        raise ValueError("Ciphertext contains invalid characters.")

    if len(text) % 2 != 0:
        raise ValueError("Ciphertext length must be even.")

    result = ""

    for i in range(0, len(text), 2):

        result += transform_pair(
            matrix,
            text[i],
            text[i + 1],
            -1
        )

    return result
