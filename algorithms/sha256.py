import hashlib


# Generate a SHA-256 hash
def generate_hash(text):

    text_bytes = text.encode("utf-8")

    digest = hashlib.sha256(text_bytes)

    return digest.hexdigest()

# Compare two SHA-256 hashes
def compare_hashes(text1, text2):

    hash1 = generate_hash(text1)

    hash2 = generate_hash(text2)

    binary1 = int(hash1, 16)

    binary2 = int(hash2, 16)

    difference = binary1 ^ binary2

    changed_bits = difference.bit_count()

    percentage = (changed_bits / 256) * 100

    return {
        "hash1": hash1,
        "hash2": hash2,
        "changed_bits": changed_bits,
        "percentage": percentage
    }
# Demonstrate SHA-256 and the avalanche effect
if __name__ == "__main__":

    text1 = input("Enter first message: ")

    text2 = input("Enter second message: ")

    result = compare_hashes(text1, text2)

    print("\nFirst message:", text1)

    print("SHA-256:", result["hash1"])

    print("\nSecond message:", text2)

    print("SHA-256:", result["hash2"])

    print("\nChanged bits:", result["changed_bits"])

    print(
        "Difference percentage:",
        f"{result['percentage']:.2f}%"
    )