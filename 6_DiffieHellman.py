# ------------------ PRIME CHECK ------------------
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


# ------------------ PRIMITIVE ROOT CHECK ------------------
def is_primitive_root(p, g):
    values = set()
    for i in range(1, p):
        values.add(pow(g, i, p))
    return len(values) == p - 1


def all_primitives(p):
    roots = []
    for g in range(2, p):
        if is_primitive_root(p, g):
            roots.append(g)
    return roots


# ---------------------------------------------------------
#                 CHOOSE PRIME p
# ---------------------------------------------------------

while True:
    p = int(input("Choose a prime number: "))
    if is_prime(p):
        break
    print(f"{p} is NOT a prime number!")


# ---------------------------------------------------------
#              CHOOSE PRIMITIVE ROOT q
# ---------------------------------------------------------

primitive_roots = all_primitives(p)
print("Primitive roots of", p, ":", primitive_roots)

while True:
    q = int(input(f"Choose a primitive root of {p}: "))
    if q in primitive_roots:
        break
    print(f"{q} is NOT a primitive root of {p}!")


# ---------------------------------------------------------
#            ALICE AND BOB PRIVATE KEYS
# ---------------------------------------------------------

while True:
    a = int(input("Alice's private key (1 < a < p): "))
    if 1 < a < p:
        break
    print("Invalid! Choose a valid private key for Alice.")

while True:
    b = int(input("Bob's private key (1 < b < p): "))
    if 1 < b < p:
        break
    print("Invalid! Choose a valid private key for Bob.")


# ---------------------------------------------------------
#                COMPUTE PUBLIC KEYS
# ---------------------------------------------------------

A = pow(q, a, p)   # Alice's public key
B = pow(q, b, p)   # Bob's public key

print("\nAlice's Public Key (A):", A)
print("Bob's Public Key (B):", B)


# ---------------------------------------------------------
#                COMPUTE SHARED SECRET
# ---------------------------------------------------------

shared_Alice = pow(B, a, p)
shared_Bob = pow(A, b, p)

print("\nComputed Shared Key by Alice:", shared_Alice)
print("Computed Shared Key by Bob  :", shared_Bob)


# ---------------------------------------------------------
#                VALIDATE SHARED SECRET
# ---------------------------------------------------------

if shared_Alice == shared_Bob:
    print("\n💡 Common Secret Key:", shared_Alice)
else:
    print("\n❌ Key exchange FAILED!")
