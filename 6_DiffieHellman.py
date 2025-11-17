p = int(input("Choose a prime number: "))  # 7
q = int(input(f"Choose a primitive root of {p}: ")) # 3

a = int(input("Alice's private key: "))  # 2
b = int(input("Bob's private key: "))    # 5

A = pow(q, a, p)        # public key of Alice 2
B = pow(q, b, p)        # public key of Bob 5

shared_secret_Alice = pow(B, a, p) # 4
shared_secret_Bob = pow(A, b, p)  # 4

if shared_secret_Alice == shared_secret_Bob:
    print("Common Secret Key: ", shared_secret_Alice)
else:
    print("Key exchange failed!")