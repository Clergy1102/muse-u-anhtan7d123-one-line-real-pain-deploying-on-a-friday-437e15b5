#!/usr/bin/env python3
"""Friday Deploy, Database Names - one line on deploying on a Friday.

Writes a single funny line (1-140 characters) to /output/entry.txt.
Every check passed; production still greeted customers by database ID.
"""

import os
from pathlib import Path

ENTRY = (
    "Friday's deploy passed every check, then production "
    "introduced customers by their database IDs."
)

MAX_CHARS = 140


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"Character count must be between 1 and {MAX_CHARS}.")
    if "\n" in entry:
        raise ValueError("Entry must be a single line.")
    for beat in ("Friday's deploy", "passed every check", "database IDs"):
        if beat not in entry:
            raise ValueError(f"Entry lost a required beat: {beat}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8", newline="")
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("Read-back verification failed.")
    print(f"{output_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
