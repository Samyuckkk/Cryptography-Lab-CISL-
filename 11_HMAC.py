import hmac
import hashlib

def hmac_sha256(key, message):
    # key and message must be bytes
    byte_key = key.encode()
    byte_message = message.encode()
    
    # Create HMAC object using SHA-256
    hmac_object = hmac.new(byte_key, byte_message, hashlib.sha256)
    
    # Return hexadecimal digest
    return hmac_object.hexdigest()

# Example usage
key = input("Enter the secret key: ")
message = input("Enter the message to authenticate: ")

hmac_value = hmac_sha256(key, message)

print("Message:", message)
print("Secret Key:", key)
print("HMAC-SHA256:", hmac_value)
