import numpy as np

def prep_text(plain_text, block_size):
    text = plain_text.upper().replace(" ", "")
    while len(text) % block_size != 0:
        text += "X"
    
    return text

def text_to_number(text):
    numbers = []
    for char in text:
        numbers.append(ord(char) - ord('A'))
    return numbers
    
def numbers_to_text(cipher_numbers):
    text = ""
    for n in cipher_numbers:
        text += chr((n % 26) + ord('A'))
    return text

def cipher_text(plain_text, key_matrix):
    block_size = key_matrix.shape[0]
    text = prep_text(plain_text, block_size)
    numbers = text_to_number(text)

    cipher_numbers = []

    for i in range(0, len(numbers), block_size):
        block = np.array(numbers[i:i+block_size])
        cipher_block = key_matrix.dot(block) % 26
        for num in cipher_block:
            cipher_numbers.append(num)

    cipher_text = numbers_to_text(cipher_numbers)
    return cipher_text


plain_text = "Samyak"
key_matrix = np.array([[3,3], [2,5]])

output = cipher_text(plain_text, key_matrix)

print("Plain Text : ", plain_text)
print("Key : ", key_matrix)
print("Encrypted Text : ", output)

