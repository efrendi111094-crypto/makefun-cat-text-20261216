"""The funniest one-line text from your cat at 3 A.M.

The cat reports like a soldier who has the situation handled: a
time stamp, the enemy located, the enemy cornered, and a supply
request that pointedly refuses rescue. Deterministic, standard
library only.
"""

import os
import sys

MAX_CHARS = 120  # gate: entry.txt is UTF-8 text of 1 to 120 characters

# The dispatch, in the order a cat on duty would send it.
TIME_STAMP = "3:04 a.m."
SIGHTING = "The red dot is in the kitchen again."
STATUS = "I have cornered it under the fridge."
REQUEST = "Send tuna, not help."


def build_text():
    """Assemble the cat's one-line text from its dispatch parts."""
    return " ".join([TIME_STAMP, SIGHTING, STATUS, REQUEST])


def validate(text):
    """Hold the line to the gate before anything is written."""
    if not text.strip():
        raise ValueError("entry text is empty")
    if text != text.strip() or "\t" in text:
        raise ValueError("entry must have no leading/trailing space or tabs")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows at most %d"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path():
    """$MAKEFUN_OUTPUT_DIR/entry.txt, else the RULES path /output/entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    text = validate(build_text())
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read back and verify byte-for-byte what the judge will see.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("read-back mismatch: %r != %r" % (written, text), file=sys.stderr)
        return 1
    print(written)
    print("(%d characters, gate max %d)" % (len(written), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
