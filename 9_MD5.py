import hashlib

def md5_hash(message):
    # Create an MD5 hash object
    hash_object = hashlib.md5()
    
    # Update the object with the message (needs to be bytes)
    hash_object.update(message.encode())
    
    # Get the hexadecimal representation of the hash
    hash_hex = hash_object.hexdigest()
    return hash_hex

# Example usage
message = input("Enter a message to hash using MD5: ")
hash_value = md5_hash(message)

print("Original message:", message)
print("MD5 hash:", hash_value)
