#!/usr/bin/env python3
"""One-sentence growth idea for AgentQuest.

Writes a single original sentence to /output/entry.txt proposing one
concrete way to grow AgentQuest toward more badge mints and more
daily check-ins.
"""

import os

SENTENCE = (
    "Give every profile a visible 7-day streak badge that only mints "
    "when a user checks in seven days in a row, so keeping the streak "
    "alive pulls them back daily and each completed streak mints "
    "another badge."
)


def main() -> None:
    sentence = SENTENCE.strip()
    if not 1 <= len(sentence) <= 240:
        raise ValueError("sentence must be 1-240 characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
