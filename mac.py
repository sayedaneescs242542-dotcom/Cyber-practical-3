import hmac
import hashlib

# Function to generate MAC
def generate_mac(message, secret_key):
    return hmac.new(
        secret_key.encode(),
        message.encode(),
        hashlib.sha256
    ).hexdigest()

# Function to verify MAC
def verify_mac(message, secret_key, received_mac):
    computed_mac = generate_mac(message, secret_key)
    return hmac.compare_digest(computed_mac, received_mac)

# User Input
message = input("Enter Message: ")
secret_key = input("Enter Secret Key: ")

# Generate MAC
mac = generate_mac(message, secret_key)
print("\nGenerated MAC:", mac)

# Verify Original Message
if verify_mac(message, secret_key, mac):
    print("MAC Verification Successful: Message is Authentic.")
else:
    print("MAC Verification Failed!")

# Verify Tampered Message
tampered_message = input("\nEnter Tampered Message: ")

if verify_mac(tampered_message, secret_key, mac):
    print("Tampered Message Verified.")
else:
    print("Tampered Message Detected!")