#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the entry sentence to /output/entry.txt and verifies it back.

Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The entry itself must be one single
sentence: a housecat's apology for knocking a full cup of coffee onto a
keyboard, with no genuine regret anywhere in it.
"""

import argparse
import os
import sys

SENTENCE = (
    "I'm sorry your coffee ended up on the keyboard, but the cup was parked "
    "in my sunbeam and I'd already claimed that spot with my butt, so "
    "technically you spilled it."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Check the sentence against the kit gate. Returns an error or None."""
    if not isinstance(text, str):
        return "entry is not text"
    if len(text) < MIN_CHARS:
        return "entry is empty"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
    if text.strip() == "":
        return "entry is only white space"
    if text != text.strip():
        return "entry has leading or trailing white space"
    if "\n" in text or "\r" in text:
        return "entry spans more than one line"
    # One single sentence: exactly one sentence-ending mark, at the end.
    terminators = sum(1 for ch in text if ch in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        return "entry is not exactly one sentence"
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--text", default=SENTENCE,
        help="sentence to validate and write (default: the entry sentence; "
             "used to test the gate, never by the judged run)")
    args = parser.parse_args(argv)
    text = args.text
    error = validate(text)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    try:
        data = text.encode("utf-8")  # strict; raises on non-UTF-8
    except UnicodeEncodeError as exc:
        print("invalid entry: not valid UTF-8 (%s)" % exc, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        back = f.read()
    if back != data:
        print("read-back mismatch: wrote %d bytes, read %d bytes"
              % (len(data), len(back)), file=sys.stderr)
        return 1
    print("wrote %s (%d characters, %d bytes)"
          % (OUTPUT_PATH, len(text), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
