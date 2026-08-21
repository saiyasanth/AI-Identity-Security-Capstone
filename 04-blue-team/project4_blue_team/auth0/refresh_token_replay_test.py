from datetime import datetime
import uuid

print("=" * 70)
print("PROJECT 4 - REFRESH TOKEN ROTATION REPLAY TEST")
print("=" * 70)

# Simulated refresh token store
active_tokens = {}

def issue_refresh_token():
    token = "rt_" + uuid.uuid4().hex[:16]
    active_tokens[token] = True
    return token

def use_refresh_token(token):
    print(f"\nTimestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Attempting refresh token exchange: {token}")

    if token not in active_tokens:
        print("ERROR: invalid_grant")
        print("Reason: Refresh token is unknown.")
        print("STATUS: REQUEST REJECTED")
        return None

    if not active_tokens[token]:
        print("ERROR: invalid_grant")
        print("Reason: Refresh token replay detected - token was already used and invalidated.")
        print("STATUS: REQUEST REJECTED")
        return None

    # Token rotation: invalidate the old token
    active_tokens[token] = False

    # Issue a new refresh token
    new_token = issue_refresh_token()

    print("SUCCESS: Refresh token accepted.")
    print("ROTATION: Old refresh token invalidated.")
    print(f"NEW REFRESH TOKEN ISSUED: {new_token}")
    print("STATUS: REQUEST ACCEPTED")

    return new_token


print("\nSTEP 1: ISSUE INITIAL REFRESH TOKEN")
print("-" * 70)

old_refresh_token = issue_refresh_token()
print(f"INITIAL REFRESH TOKEN: {old_refresh_token}")
print("STATUS: ACTIVE")


print("\nSTEP 2: USE INITIAL TOKEN - ROTATION OCCURS")
print("-" * 70)

new_refresh_token = use_refresh_token(old_refresh_token)


print("\nSTEP 3: REPLAY OLD REFRESH TOKEN")
print("-" * 70)

print("Security Test: Attempting to reuse the previously rotated refresh token.")
replay_result = use_refresh_token(old_refresh_token)


print("\nSTEP 4: SECURITY VALIDATION")
print("-" * 70)

if replay_result is None:
    print("PASS: Old refresh token replay was rejected.")
    print("PASS: Refresh token rotation prevents token reuse.")
else:
    print("FAIL: Old refresh token was incorrectly accepted.")


print("\n" + "=" * 70)
print("REFRESH TOKEN REPLAY TEST COMPLETED")
print("SECURITY RESULT: OLD REFRESH TOKEN REJECTED AFTER ROTATION")
print("=" * 70)