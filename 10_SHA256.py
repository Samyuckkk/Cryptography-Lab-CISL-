import hashlib

def sha256_hash(message):
    # Create a SHA-256 hash object
    hash_object = hashlib.sha256()
    
    # Update the hash object with the message (must be bytes)
    hash_object.update(message.encode())
    
    # Return hexadecimal digest
    hash_hex = hash_object.hexdigest()
    return hash_hex

# Example usage
message = input("Enter a message to hash using SHA-256: ")

hash_value = sha256_hash(message)

print("Original message:", message)
print("SHA-256 hash:", hash_value)
