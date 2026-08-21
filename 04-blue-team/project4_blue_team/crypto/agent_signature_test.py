from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidSignature
from datetime import datetime

print("=" * 70)
print("PROJECT 4 - CRYPTOGRAPHIC AGENT IDENTITY BINDING TEST")
print("=" * 70)

# Load the Ed25519 private key
with open("agent_private_key.pem", "rb") as key_file:
    private_key = serialization.load_pem_private_key(
        key_file.read(),
        password=None
    )

# Load the Ed25519 public key
with open("agent_public_key.pem", "rb") as key_file:
    public_key = serialization.load_pem_public_key(
        key_file.read()
    )

# Original agent message
original_message = "Transfer approved: amount=1000"
message_bytes = original_message.encode("utf-8")

print("\nORIGINAL AGENT MESSAGE:")
print(original_message)

# Sign the original message
signature = private_key.sign(message_bytes)

print("\nSIGNATURE GENERATED SUCCESSFULLY")
print("Message signed using Ed25519 private key")

# Verify the original message first
print("\nVERIFYING ORIGINAL MESSAGE...")

try:
    public_key.verify(signature, message_bytes)
    print("SIGNATURE VERIFICATION: SUCCESS")
    print("Original message accepted and processed.")
except InvalidSignature:
    print("SIGNATURE VERIFICATION: FAILED")

print("\n" + "=" * 70)
print("TAMPERED AGENT MESSAGE TEST")
print("=" * 70)

# Change the message AFTER it was signed
tampered_message = "Transfer approved: amount=1001"
tampered_bytes = tampered_message.encode("utf-8")

print("\nOriginal signed message:")
print(original_message)

print("\nTampered received message:")
print(tampered_message)

print("\nOne character/value was changed after signing.")
print("Attempting signature verification...")

# Verify the tampered message using the original signature
try:
    public_key.verify(signature, tampered_bytes)

    # This should never happen
    print("SIGNATURE VERIFICATION: SUCCESS")
    print("Message accepted.")

except InvalidSignature:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\nSIGNATURE VERIFICATION FAILED")
    print("ERROR: Message integrity check failed")
    print("ERROR: Tampered agent message rejected")
    print("Timestamp:", timestamp)
    print("Identity: agent-project4")
    print("Status: MESSAGE NOT PROCESSED")

print("\n" + "=" * 70)
print("CRYPTOGRAPHIC IDENTITY BINDING TEST COMPLETED")
print("=" * 70)