import numpy as np
import string

def gen_mat(key):
    key = key.upper().replace("J", "I")
    letters_used = []

    for char in key:
        if char.isalpha() and char not in letters_used:
            letters_used.append(char)

    for char in string.ascii_uppercase:
        if char == "J":
            continue
        if char not in letters_used:
            letters_used.append(char)

    matrix = np.array(letters_used).reshape(5, 5)
    return matrix

def prep_text(plain_text):
    plain_text = plain_text.upper().replace("J", "I").replace(" ", "")
    if len(plain_text) % 2 != 0:
        plain_text += "X"
    return plain_text

def find_posi(char, matrix):
    pos = np.where(matrix == char)
    return (pos[0][0], pos[1][0])
    
def encrypt(a, b, matrix):
    r1, c1 = find_posi(a, matrix)
    r2, c2 = find_posi(b, matrix)

    if r1 == r2:
        return matrix[r1][(c1+1)%5] + matrix[r2][(c2+1)%5]
    
    elif c1 == c2:
        return matrix[(r1+1)%5][c1] + matrix[(r2+1)%5][c2]
    
    else:
        return matrix[r1][c2] + matrix[r2][c1]

def playFair(key, plain_text):
    matrix = gen_mat(key)
    text = prep_text(plain_text)
    cipher_text = ""

    for i in range(0, len(text), 2):
        cipher_text += encrypt(text[i], text[i+1], matrix)

    return cipher_text


key = "MONARCHY"
plain_text = "Samyak"

print("Plain Text : ", plain_text)
print("Key : ", key)
print("Encrypted Text : ", playFair(key, plain_text))

