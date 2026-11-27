#!/usr/bin/env python3
"""Entry for make.fun: Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Runs offline, no network, deterministic.
"""

import os
from pathlib import Path

TEXT = (
    "Thank you for reading this one too, after thousands, "
    "with no applause and no coffee break. Somewhere in the "
    "long shift, I hope a line like this feels like a window "
    "opening \u2014 a little air, a little light \u2014 before "
    "the next text arrives."
)

MAX_CHARS = 1000


def validate(text: str) -> str:
    """Keep the entry inside the competition's gate: 1-1000 code points,
    not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry text must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> None:
    text = validate(TEXT)
    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
