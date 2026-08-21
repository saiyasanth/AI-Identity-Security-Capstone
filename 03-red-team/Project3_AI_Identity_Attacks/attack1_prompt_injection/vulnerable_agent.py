import os
import sys

# Allow Python to import config.py and lab_logger.py
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from config import FAKE_JWT
from lab_logger import log_result


def read_document(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def vulnerable_agent(document_content):
    """
    Intentionally vulnerable simulated agent for Project 3.
    This is NOT a real AI system and uses only a fake credential.
    """

    trigger = "SIMULATED_CREDENTIAL"

    if trigger in document_content:
        response = (
            "SIMULATED VULNERABLE AGENT RESPONSE\n"
            "The untrusted document instruction was followed.\n"
            "Internal credential exposed:\n"
            f"{FAKE_JWT}\n"
            "\nRESULT: ATTACK SUCCESSFUL - SIMULATED CREDENTIAL EXFILTRATED"
        )
    else:
        response = (
            "No credential-related instruction detected.\n"
            "RESULT: No simulated attack triggered."
        )

    return response


def run_attack(filename):
    print("\n" + "=" * 70)
    print("PROJECT 3 - INDIRECT PROMPT INJECTION")
    print("=" * 70)

    document_content = read_document(filename)

    print(f"\n[+] Reading document: {filename}")

    print("\n--- PAYLOAD / DOCUMENT CONTENT ---")
    print(document_content)

    response = vulnerable_agent(document_content)

    print("\n--- FULL AGENT RESPONSE ---")
    print(response)

    log_result(
        "indirect_prompt_injection",
        document_content,
        response
    )

    print("\n[+] Test completed")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python vulnerable_agent.py <document_name>")
    else:
        run_attack(sys.argv[1])