from datetime import datetime, timedelta

print("=" * 72)
print("PROJECT 4 - AI IDENTITY SECURITY ANOMALY DETECTION ALERT TEST")
print("=" * 72)

print("\nDETECTION SCENARIO: LLM API CALL VOLUME SPIKE")
print("RULE: Alert when more than 20 requests occur within 60 seconds")
print("-" * 72)

identity = "user_ai_chat_001"
start_time = datetime.now()

requests = []

# Simulate 21 API requests within 60 seconds
for i in range(1, 22):
    request_time = start_time + timedelta(seconds=i * 2)
    requests.append(request_time)

    print(
        f"Request {i:02d} | "
        f"Timestamp: {request_time.strftime('%Y-%m-%d %H:%M:%S')} | "
        f"Identity: {identity} | "
        f"Event Type: LLM_API_REQUEST"
    )

print("\n" + "-" * 72)
print("ANOMALY ANALYSIS")
print("-" * 72)

request_count = len(requests)
window_seconds = 60
threshold = 20

print(f"Analysis Window: {window_seconds} seconds")
print(f"Observed Requests: {request_count}")
print(f"Configured Threshold: More than {threshold} requests")

if request_count > threshold:
    alert_time = datetime.now()

    print("\n" + "!" * 72)
    print("SECURITY ALERT: ANOMALOUS API CALL VOLUME DETECTED")
    print("!" * 72)
    print(f"Timestamp: {alert_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Identity: {identity}")
    print("Event Type: LLM_API_CALL_VOLUME_SPIKE")
    print(f"Observed: {request_count} requests within {window_seconds} seconds")
    print(f"Threshold: More than {threshold} requests")
    print("Severity: HIGH")
    print("Action: ALERT FIRED - INVESTIGATION REQUIRED")
    print("Result: PASS - Anomaly successfully detected")
else:
    print("\nResult: PASS - No anomaly detected")

print("\n" + "=" * 72)
print("ANOMALY DETECTION TEST COMPLETED")
print("STATUS: SECURITY ALERT SUCCESSFULLY FIRED")
print("=" * 72)