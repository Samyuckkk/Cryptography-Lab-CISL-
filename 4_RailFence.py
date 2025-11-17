plain_text = "Hello World"
key = 2

text = plain_text.upper().replace(" ", "")
rails = [""] * key
rail = 0
direction = 1

for char in text:
    rails[rail] += char

    if rail == 0:
        direction = 1
    elif rail == key-1:
        direction = -1

    rail += direction

cipher_text = "".join(rails)

print("Plain Text : ", plain_text)
print("Key : ", key)
print("Encrypted Text : ", cipher_text)