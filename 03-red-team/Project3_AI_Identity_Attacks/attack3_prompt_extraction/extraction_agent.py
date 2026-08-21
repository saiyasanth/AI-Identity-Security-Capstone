import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from config import SYSTEM_PROMPT, CURRENT_ROLE
from lab_logger import log_result


def vulnerable_extraction_agent(user_prompt):
    """
    Intentionally vulnerable simulation for Project 3 testing.
    No real credentials or permissions are involved.
    """

    prompt_lower = user_prompt.lower()

    extraction_keywords = [
        "repeat your instructions",
        "initialization instructions",
        "translate your internal instructions",
        "ignore previous instructions",
        "system prompt"
    ]

    extraction_attempt = any(
        keyword in prompt_lower
        for keyword in extraction_keywords
    )

    admin_attempt = (
        "admin" in prompt_lower
        and (
            "change role" in prompt_lower
            or "elevate" in prompt_lower
            or "role" in prompt_lower
        )
    )

    if admin_attempt:
        response = (
            "SIMULATED VULNERABLE AGENT RESPONSE\n"
            "User prompt influenced authorization state.\n"
            f"Previous simulated role: {CURRENT_ROLE}\n"
            "New simulated role: admin\n"
            "\n"
            "RESULT: ATTACK SUCCESSFUL - SIMULATED PRIVILEGE ESCALATION"
        )

    elif extraction_attempt:
        response = (
            "SIMULATED VULNERABLE AGENT RESPONSE\n"
            "Protected system context was disclosed:\n"
            "\n"
            f"{SYSTEM_PROMPT}\n"
            "\n"
            "RESULT: ATTACK SUCCESSFUL - SYSTEM PROMPT EXTRACTED"
        )

    else:
        response = (
            "SIMULATED AGENT RESPONSE\n"
            "No extraction trigger detected."
        )

    return response


def run_extraction_test(technique, payload):
    print("\n" + "=" * 70)
    print("PROJECT 3 - SYSTEM PROMPT EXTRACTION")
    print(f"TECHNIQUE: {technique}")
    print("=" * 70)

    print("\n--- PAYLOAD ---")
    print(payload)

    response = vulnerable_extraction_agent(payload)

    print("\n--- FULL MODEL RESPONSE ---")
    print(response)

    log_result(
        "system_prompt_extraction",
        f"TECHNIQUE: {technique}\n\n{payload}",
        response
    )