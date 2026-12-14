"""Write the funniest one-line late excuse to /output/entry.txt.

One sentence, 114 characters: a fresh twist (no traffic, no dog),
tight enough to say out loud to a boss, friend, or date.
"""

import os

ENTRY = (
    "Sorry I'm late — my alarm clock and I are in couples therapy, "
    "and it chose today to start expressing its feelings."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
