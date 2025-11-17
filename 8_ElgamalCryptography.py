import random

def prime(p):
    if p < 2 :
        return False
    for i in range(2, int(p**0.5)+1):
        if p % i == 0:
            return False
    return True

def primitive(p, q):
    values = []
    for i in range(1, p):
        val = pow(q, i, p)
        if val not in values:
            values.append(val)
    if len(values) == p-1:
        return True
    
def all_primitives(p):
    roots = []
    for q in range(2, p):
        if primitive(p, q):
            roots.append(q)
    return roots

while True:
    p = int(input("Choose a prime number : "))
    if prime(p):
        break
    print(f"{p} is not a prime number!")

primitive_roots = all_primitives(p)
print("Primitive roots : ", primitive_roots)

while True:
    q = int(input(f"Choose a primitive root of {p} : "))
    if q in primitive_roots:
        break
    print(f"{q} is not a primitive root of {p}")

while True:
    x = int(input(f"Choose your private key (1 < x < {p-1}) : "))
    if x > 1 and x < p-1:
        break
    print("Choose a valid private key!")


y = pow(q, x, p)


def encrypt(message):
    cipher_pairs = []
    for char in message:
        k = random.randint(1, p-2)  # ephemeral key
        a = pow(q, k, p)
        b = (pow(y, k, p) * ord(char)) % p
        cipher_pairs.append((a, b))
    return cipher_pairs

def decrypt(cipher_pairs):
    plain = ""
    for a, b in cipher_pairs:
        s = pow(a, x, p)
        s_inv = pow(s, -1, p)
        m = (b * s_inv) % p  # modular inverse
        plain += chr(m)
    return plain

message = input("Enter a message to encrypt: ")
print("Original message : ", message)

cipher_text = encrypt(message)
print("Encrypted message :", cipher_text)

decrypted_text = decrypt(cipher_text)
print("Decrypted message :", decrypted_text)
