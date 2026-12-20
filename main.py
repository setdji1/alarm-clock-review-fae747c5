"""Write the one-line alarm clock review entry for make.fun."""

import os

ENTRY = (
    "4/5: at 6:30 it screams like a smoke alarm with a grudge, "
    "then rents my surrender back in nine-minute snoozes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 140-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
