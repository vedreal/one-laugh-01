"""One line, one laugh.

Entry for the make.fun bounty
u-deysumbrella-one-line-one-laugh-e0cdcda9.

The joke: my smoke alarm goes off every time I cook, which is
impressive commitment from a device that has never tasted my food.
The laugh comes from the idea itself -- a gadget judging cooking
it cannot eat -- not from a pun or a meme. One line, plain words,
lands on a single read.

The program writes the single line to /output/entry.txt.
"""

import os

ENTRY = (
    "My smoke alarm goes off every time I cook, which is impressive "
    "commitment from a device that has never tasted my food."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
