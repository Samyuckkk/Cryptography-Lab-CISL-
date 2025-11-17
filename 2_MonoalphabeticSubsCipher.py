alphabet = 'abcdefghijklmnopqrstuvwxyz'
key = 'qwertyuiopasdfghjklzxcvbnm'

def encrypt(plaintext):
    encrypted_text = ""
    for char in plaintext:
        if char.islower():
            index = alphabet.index(char)
            encrypted_text += key[index]
        elif char.isupper():
            index = alphabet.index(char.lower())
            encrypted_text += key[index].upper()
            
    return encrypted_text

def decrypt(encrypted_text):
    decrypted_text = ""
    for char in encrypted_text:
        if char.islower():
            index = key.index(char)
            decrypted_text += alphabet[index]
        elif char.isupper():
            index = key.index(char.lower())
            decrypted_text += alphabet[index].upper()

    return decrypted_text

plaintext = input("Enter text : ")
ciphertext = encrypt(plaintext)
decipher = decrypt(ciphertext)

print("Plain text : ", plaintext)
print("Encrypted text : ", ciphertext)
print("Decrypted text : ", decipher)
