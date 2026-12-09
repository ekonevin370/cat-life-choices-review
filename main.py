#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes exactly one line (1-199 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt if the env var is unset).
"""

import os

ENTRY = (
    "Review: works all day for numbers on a screen, comes home smelling "
    "of strangers, and leaves my bowl empty — yet still expects me to "
    "pretend he's in charge. One star; would not re-adopt."
)

MAX_CHARS = 199

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(entry: str, output_dir: str) -> str:
    """Write exactly one line to entry.txt, enforcing the 1-199 char rule."""
    line = entry.strip().replace("\n", " ")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return line


def main() -> None:
    write_entry(ENTRY, OUTPUT_DIR)


if __name__ == "__main__":
    main()
