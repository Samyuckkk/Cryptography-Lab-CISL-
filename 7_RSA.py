import math

# ---- PRIME CHECK ----
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


# ---- GCD ----
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# ---- Modular Inverse ----
def modular_inverse(e, phi):
    for d in range(1, phi):
        if (d * e) % phi == 1:
            return d
    return None


# ---------------------------------------------------------
#                 INPUT PRIME NUMBERS
# ---------------------------------------------------------

while True:
    p = int(input("Choose 1st prime number : "))
    if is_prime(p):
        break
    print(f"{p} is NOT a prime number!")

while True:
    q = int(input("Choose 2nd prime number : "))
    if is_prime(q):
        break
    print(f"{q} is NOT a prime number!")


# ---------------------------------------------------------
#           COMPUTE n AND φ(n)
# ---------------------------------------------------------

n = p * q
phi = (p - 1) * (q - 1)

print("Computed n =", n)
print("Computed phi =", phi)


# ---------------------------------------------------------
#           CHOOSE PUBLIC EXPONENT e
# ---------------------------------------------------------

while True:
    e = int(input(f"Choose public component e (1 < e < {phi} AND gcd(e, phi)=1): "))
    if 1 < e < phi and gcd(e, phi) == 1:
        break
    print(f"{e} is NOT valid. Ensure 1 < e < {phi} AND gcd(e, phi)=1")


# ---------------------------------------------------------
#               COMPUTE PRIVATE KEY d
# ---------------------------------------------------------

d = modular_inverse(e, phi)

if d is None:
    print("Error: Could not compute modular inverse!")
    exit()

print("\nPublic Key (e, n):", (e, n))
print("Private Key (d, n):", (d, n))


# ---------------------------------------------------------
#                  ENCRYPTION
# ---------------------------------------------------------

def encrypt(message, e, n):
    cipher = []
    for char in message:
        c = pow(ord(char), e, n)
        cipher.append(c)
    return cipher


# ---------------------------------------------------------
#                  DECRYPTION
# ---------------------------------------------------------

def decrypt(cipher, d, n):
    plain = ""
    for c in cipher:
        m = pow(c, d, n)
        plain += chr(m)
    return plain


# ---------------------------------------------------------
#                 USER MESSAGE
# ---------------------------------------------------------

message = input("\nEnter your message: ")
print("Original message:", message)

cipher_text = encrypt(message, e, n)
print("Encrypted message:", cipher_text)

decrypted_text = decrypt(cipher_text, d, n)
print("Decrypted message:", decrypted_text)
