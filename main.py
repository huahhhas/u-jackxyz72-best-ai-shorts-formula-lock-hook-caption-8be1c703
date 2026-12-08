"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes one repeatable formula (<=60s Shorts) to /output/entry.txt.
"""

import os

ENTRY = (
    "HOOK 0-2s: 06:00 alarm+wallet: 'My AI farmed testnet while I slept "
    "— broke one rule.' CAPS: word-by-word bold, yellow $/times pull eyes. "
    "MAP: 02:00 CLAIM, 03:30 SWAP, 05:00 FAIL, 28s balance pays "
    "loop, 'next: recover?' TOOLS: GPT+11Labs+CapCut, 9:16, cut 1.2s. "
    "Locks repeat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
