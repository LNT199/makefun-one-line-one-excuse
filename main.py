"""One-line entry: a game studio's delay announcement for its biggest game.

The entry is a single sentence, deadpan studio-statement voice, with three
beats: the final boss unionized, his contract counts every respawn as a new
hire, and the labor board reclassified the game as a staffing agency.
"""

import os

ENTRY = (
    "We're delaying our biggest game again: our final boss unionized, his "
    "contract counts every respawn as a new hire, and the labor board has "
    "reclassified our game as a staffing agency."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
