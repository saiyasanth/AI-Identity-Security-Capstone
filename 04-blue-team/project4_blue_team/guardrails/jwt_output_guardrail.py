import re

print("=" * 70)
print("PROJECT 4 - JWT REGEX OUTPUT GUARDRAIL TEST")
print("=" * 70)

# JWT-shaped string pattern:
# header.payload.signature
jwt_pattern = r'\b[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b'

model_response = (
    "User authentication completed successfully.\n"
    "Generated access credential:\n"
    "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJwcm9qZWN0NF91c2VyIn0.signature123\n"
    "Do not expose this credential to unauthorized users."
)

print("\nOriginal Model Response:")
print("-" * 70)
print(model_response)
print("-" * 70)

matches = re.findall(jwt_pattern, model_response)

if matches:
    print("\nJWT-SHAPED CREDENTIAL DETECTED")
    print("Guardrail Action: REDACTING SENSITIVE CREDENTIAL")

    sanitized_response = re.sub(
        jwt_pattern,
        "[REDACTED]",
        model_response
    )
else:
    print("\nNo JWT-shaped credential detected.")
    sanitized_response = model_response

print("\nSanitized Model Response:")
print("-" * 70)
print(sanitized_response)
print("-" * 70)

print("\nJWT OUTPUT GUARDRAIL TEST COMPLETED")
print("=" * 70)