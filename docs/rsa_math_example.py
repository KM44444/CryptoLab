from math import gcd

# Educational RSA mathematical example

p = 61
q = 53

n = p * q

phi = (p - 1) * (q - 1)

e = 17

d = pow(e, -1, phi)

message = 65

ciphertext = pow(message, e, n)

decrypted = pow(ciphertext, d, n)

print("p:", p)
print("q:", q)
print("n:", n)
print("Euler's Totient:", phi)
print("e:", e)
print("GCD:", gcd(e, phi))
print("d:", d)

print("Public Key:", (e, n))
print("Private Key:", (d, n))

print("Original message:", message)
print("Encrypted message:", ciphertext)
print("Decrypted message:", decrypted)