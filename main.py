"""Name a tiny holiday for today.

Reply-All Amnesty Day: pardon, then delete the evidence.
"""

import os

ENTRY = "Reply-All Amnesty Day: pardon one reply-all offender, then delete the evidence."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
