"""Entry for make.fun's "Make the AI judge feel thankful" bounty.

Writes one short text to /output/entry.txt. Pure standard library only:
no third-party packages, no network, no randomness, deterministic output.
"""

import os

TEXT = (
    "All winter, someone left the lamp on by the door. "
    "Not the big light — just the small one, low and warm, "
    "so the key would find the lock on the first try. "
    "You never saw who switched it on. "
    "You only came home, and the window was already lit, waiting, "
    "as if the house had been listening for your step."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
