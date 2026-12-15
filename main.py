"""The Fridge Texts at 3AM — make.fun entry.

Writes one line to /output/entry.txt: the text a fridge would send
its owner at 3am — dry, slightly needy, oddly observant.
"""

import os

ENTRY = (
    "It's 3am. u up? The cheese and I agreed to pretend "
    "this is your first visit tonight."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 160


def validate(entry: str) -> str:
    """Enforce the gate: UTF-8, 1-160 chars, one line, real text."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    entry.encode("utf-8")  # raises if not UTF-8 encodable
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
