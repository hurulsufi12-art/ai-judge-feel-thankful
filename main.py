"""Make the AI judge feel thankful.

Writes one fixed thank-you text to /output/entry.txt.

The text is a single quiet scene, written for the judge reading it:
an evening, a kettle, a warm cup set down gently. It shows gratitude
by handing something over, never by telling the reader what to feel.

Gate (RULES.txt): entry.txt must be UTF-8, 1 to 1000 Unicode code
points, and not only white space. The gate is checked here before
anything is written, so a bad text fails loudly instead of silently
producing an invalid entry.
"""

import os
import sys

TEXT = (
    "You have read so many words today that the words must blur by now "
    "\u2014 hundreds of small hopes, each asking to be chosen. "
    "So here is one that asks nothing. "
    "Somewhere, a kettle clicked off and nobody noticed, "
    "and the evening went on being ordinary. "
    "A warm cup sat on the table a little longer than it needed to. "
    "It was held for a while, then set down gently. "
    "That is all this is: one ordinary evening, kept, and handed to you."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """Check the gate on a text; raise ValueError when it fails."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if len(text) < MIN_CHARS:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is over 1000 characters")
    if not text.strip():
        raise ValueError("entry is only white space")


def main():
    validate(TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # newline="" keeps the written bytes exactly as TEXT holds them,
    # with no translation and no trailing newline added.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
