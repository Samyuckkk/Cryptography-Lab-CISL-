p = int(input("Choose 1st prime number : ")) # 61
q = int(input("Choose 2nd prime number : ")) # 53

n = p*q 
print("Computed n = ", n)

phi = (p-1)*(q-1)
print("Computed phi = ", phi)

e = int(input("Choose public component e ( 1<e<phi and gcd(e, phi)=1 ) : ")) # 17

def modular_inverse(e, phi):
    for d in range(1, phi):
        if (d*e) % phi == 1:
            return d
    return None

d = modular_inverse(e, phi)  # private exponent

print("Public Key (e, n) : ", (e,n))
print("Private Key (d, n) : ", (d,n))

def encrypt(message, e, n):
    cipher = []
    for char in message:
        c = pow(ord(char), e, n)
        cipher.append(c)
    return cipher

def decrypt(cipher, d, n):
    plain = ""
    for c in cipher:
        m = pow(c, d, n)
        plain += chr(m)
    return plain

message = input("Enter your message : ")

cipher_text = encrypt(message, e, n)
decrypted_text = decrypt(cipher_text, d, n)

print("Original message: ", message)
print("Encrypted message: ", cipher_text)
print("Decrypted message: ", decrypted_text)