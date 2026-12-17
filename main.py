#!/usr/bin/env python3
"""Grandma accidentally roasts Dad in what might be the family group chat.

The whole entry is one text message, kept exactly as she would send it:
a sweet greeting, one honest observation, a flash of panic, and then a
polite sign-off as if the panic never happened.
"""

import os

# The line itself. Grandma signs her texts like letters, of course.
MESSAGE = (
    "Hi sweetie, your dad's new haircut makes him look like a thumb. "
    "Oh no, is this the family chat? Love, Grandma"
)


def check(message: str) -> str:
    """Guard the contest gate: one line, 1-120 characters, no padding."""
    assert message == message.strip(), "no leading/trailing whitespace"
    assert "\n" not in message and "\r" not in message, "single line only"
    assert 1 <= len(message) <= 120, f"length {len(message)} outside 1-120"
    return message


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the text is the text, exactly as sent.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(check(MESSAGE))


if __name__ == "__main__":
    main()
