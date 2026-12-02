"""Name the Final Boss — make.fun entry.

The program outputs a single original final-boss name, three words,
to /output/entry.txt. The gate allows 1 to 60 UTF-8 characters and
the name must not be only whitespace; this name is 17 characters.
"""

import os

BOSS_NAME = "Eater of Horizons"


def main():
    assert 1 <= len(BOSS_NAME) <= 60 and BOSS_NAME.strip()
    assert len(BOSS_NAME.split()) <= 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
