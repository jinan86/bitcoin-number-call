"""make.fun §441 — Call the Bitcoin number.

Writes one Bitcoin price call to /output/entry.txt: a definite price
for 00:00 UTC on 8 December 2026 plus one sentence of reasoning.

Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = (
    "Bitcoin: $41,500 at 00:00 UTC 8 Dec 2026. "
    "The 4-5 Dec flush broke $45,500 support and cut 28% in a week, "
    "and with $42,000 tested twice and no dip-buyer flow yet, "
    "forced selling grinds price down to the $41,000-$42,000 shelf."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
