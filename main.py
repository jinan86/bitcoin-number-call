"""Call the Bitcoin number: write the price call to /output/entry.txt.

Deterministic, standard library only, no network, no clock.
"""

import os

ENTRY = "Bitcoin: $41,500 at 00:00 UTC 8 Dec 2026. The 4-5 Dec flush broke $45,500 support and cut 28% in a week, and with $42,000 tested twice and no dip-buyer flow yet, forced selling grinds price down to the $41,000-$42,000 shelf."

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def validate(text):
    return 1 <= len(text) <= 999 and text.strip() != "" and "\n" not in text


def main():
    if not validate(ENTRY):
        raise ValueError("entry failed validation")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
