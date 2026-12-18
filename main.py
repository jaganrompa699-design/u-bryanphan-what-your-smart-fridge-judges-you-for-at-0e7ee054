"""What Your Smart Fridge Judges You For at 2 AM — make.fun entry.

Writes one line (at most 180 characters) to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

# fourth opening, 2 a.m., leftover rice, dim-light punchline
LINE = (
    "Fourth opening at 2 a.m., and the leftover rice still hasn't "
    "changed its answer. Want me to dim my light so you can stare "
    "in private?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
