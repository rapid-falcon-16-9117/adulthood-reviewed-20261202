"""Adulthood, Reviewed in One Sentence.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt,
or /output/entry.txt when the variable is unset.
Python 3.13, standard library only.
"""

import os

ENTRY = (
    "One star: Sunday, 8pm, ironing shirts for work I hate, "
    "eating standing up, Googling 'is 34 too old to start over' "
    "like a weather forecast."
)


def main() -> None:
    # Gate self-check: entry must be 1-160 chars of non-whitespace text.
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry is empty or whitespace-only")
    if len(ENTRY) != len(ENTRY.strip()):
        raise SystemExit("entry has leading/trailing whitespace")
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-160")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
