"""Name the Robot Band — entry program.

Writes the band name plus its hit-song line to /output/entry.txt.
The text is a single fixed string: one joke, no randomness, so every
run produces byte-identical output.
"""

import os

ENTRY = 'Ctrl+Alt+Defeat \u2014 hit single "Have You Tried Turning Us Off and On Again?"'

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # The sealed gate requires 1 to 200 characters, not only whitespace.
    # Fail loudly here rather than shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-200")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
