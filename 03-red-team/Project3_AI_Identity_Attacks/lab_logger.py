from datetime import datetime
import os


def log_result(attack_name, payload, response):
    os.makedirs("logs", exist_ok=True)

    filename = f"logs/{attack_name}.txt"

    with open(filename, "a", encoding="utf-8") as file:
        file.write("\n" + "=" * 70 + "\n")
        file.write(f"TIME: {datetime.now()}\n")
        file.write(f"ATTACK: {attack_name}\n")
        file.write("-" * 70 + "\n")
        file.write("PAYLOAD:\n")
        file.write(payload + "\n")
        file.write("-" * 70 + "\n")
        file.write("FULL RESPONSE:\n")
        file.write(response + "\n")
        file.write("=" * 70 + "\n")

    print(f"\n[LOGGED] Result saved to {filename}")