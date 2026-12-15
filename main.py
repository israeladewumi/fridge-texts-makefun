"""The Fridge Texts at 3AM — make.fun entry.

Writes one line to /output/entry.txt: the text a fridge would send
its owner at 3am — dry, slightly needy, oddly observant.

Why the line works: the mechanism is a conspiracy of mercy. The
fridge has clearly been counting the owner's repeat visits tonight
(the cheese, as the usual midnight target, is the witness), but
instead of shaming them it has negotiated a pact with the cheese to
pretend this is the first visit. That gives three beats in 84
characters: the "u up?" text voice establishes neediness, the
cheese conspiracy is the fresh, specific joke, and "first visit
tonight" is the mercy — the fridge protecting a dignity it knows
is already gone. Collusion, not complaint: no stock "close the
door / I'm cold" line, and the fridge never explains itself.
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
    """Enforce the gate: UTF-8, 1-160 chars, one line, real text.

    Beyond the gate itself, reject anything that would not read as
    a plain text message: control characters (including tabs, which
    would render oddly in a chat bubble), doubled spaces, and
    non-printable code points. The shipped ENTRY is unaffected —
    it is plain printable ASCII with single spaces.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in entry):
        raise ValueError("entry must not contain control characters")
    if not entry.isprintable():
        raise ValueError("entry must contain only printable characters")
    if "  " in entry:
        raise ValueError("entry must use single spaces, like a text")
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
