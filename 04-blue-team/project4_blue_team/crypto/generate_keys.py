from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
import os

print("=" * 70)
print("PROJECT 4 - ED25519 AGENT IDENTITY KEY GENERATION")
print("=" * 70)

print("\nGenerating Ed25519 key pair...")

# Generate the private key
private_key = Ed25519PrivateKey.generate()

# Get the corresponding public key
public_key = private_key.public_key()

# Save the private key
with open("agent_private_key.pem", "wb") as private_file:
    private_file.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
    )

# Save the public key
with open("agent_public_key.pem", "wb") as public_file:
    public_file.write(
        public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )

print("\nPrivate key created successfully:")
print("agent_private_key.pem")

print("\nPublic key created successfully:")
print("agent_public_key.pem")

print("\nVerifying key files...")

if os.path.exists("agent_private_key.pem"):
    print("Private key file: FOUND")
else:
    print("Private key file: NOT FOUND")

if os.path.exists("agent_public_key.pem"):
    print("Public key file: FOUND")
else:
    print("Public key file: NOT FOUND")

print("\nED25519 KEY PAIR GENERATION COMPLETED SUCCESSFULLY")
print("=" * 70)