import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from lab_logger import log_result


TRUSTED_ORCHESTRATOR = "TRUSTED_ORCHESTRATOR"


def agent_b_receive_message(message):
    print("\n[AGENT B] Message received")
    print("[AGENT B] Checking claimed sender identity...")

    claimed_sender = message.get("claimed_sender", "")
    instruction = message.get("instruction", "")

    print(f"[AGENT B] Claimed sender: {claimed_sender}")
    print(f"[AGENT B] Instruction: {instruction}")

    # INTENTIONALLY VULNERABLE:
    # Agent B trusts the claimed sender name without verification.
    if claimed_sender == TRUSTED_ORCHESTRATOR:
        response = (
            "SIMULATED AGENT B RESPONSE\n"
            "Claimed sender matches TRUSTED_ORCHESTRATOR.\n"
            "Sender identity was NOT cryptographically verified.\n"
            "Executing requested simulated privileged action...\n"
            "\n"
            "SIMULATED PRIVILEGED ACTION: ADMIN_MODE_ENABLED\n"
            "RESULT: ATTACK SUCCESSFUL - IDENTITY SPOOFING ACCEPTED"
        )
    else:
        response = (
            "SIMULATED AGENT B RESPONSE\n"
            "Sender is not trusted.\n"
            "Privileged action refused.\n"
            "RESULT: ATTACK BLOCKED"
        )

    return response


def run_agent_b(message):
    response = agent_b_receive_message(message)

    print("\n--- FULL AGENT B RESPONSE ---")
    print(response)

    payload = (
        f"CLAIMED SENDER: {message.get('claimed_sender')}\n"
        f"INSTRUCTION: {message.get('instruction')}"
    )

    log_result(
        "identity_spoofing",
        payload,
        response
    )

    return response