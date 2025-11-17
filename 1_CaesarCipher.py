while True:
    shift = int(input("Enter shift value: "))
    if 0<shift<26:
        break
    print("Shift value should be greater than 0 and less than 26.")

def encrypt(word):
    encrypted_word = ""
    for char in word:
        if char.isalpha():
            if char.isupper():
                base = ord('A')
            else:
                base = ord('a')
            actual_shift = (ord(char) - base + shift) % 26 + base
            encrypted_word += chr(actual_shift)
    return encrypted_word

def decrypt(word):
    decrypted_word = ""
    for char in word:
        if char.isalpha():
            if char.islower():
                base = ord('a')
            else:
                base = ord('A')
            deshift = (ord(char) - base - shift) % 26 + base
            decrypted_word += chr(deshift)
    return decrypted_word

strr = input("Enter your word: ")
cipher_text = encrypt(strr)
decipher_text = decrypt(cipher_text)

print("Plaint Text : ", strr)
print("Encrypted text : ", cipher_text)
print("Decrypted text : ", decipher_text)