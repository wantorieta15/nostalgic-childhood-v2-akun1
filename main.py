"""Nostalgic Childhood v2 (Akun 1) — Make Fun bounty entry.

Reviser rewrite: the entry text is assembled by build_entry() from six
short lines and checked by validate_entry() before anything is written.
The output is one single sentence (exactly one full stop, at the very
end) spread over six lines — the multi-line shape follows the verified
Brave #1 winner, which carries ten newlines inside one sentence.

Bounty: Make the AI Judge Feel Nostalgic: A Childhood Memory.
Gate: 1-280 characters, one sentence. v2 entry: 270 characters.
Angle: the ice-cream cart at the fence — barefoot on warm concrete,
coins sweating in a fist, the red ice cream melting down a wrist,
the whole summer in one sticky hand.
"""

import os

MAX_CHARS = 280
MIN_CHARS = 1

# The six lines of the entry, in order. No line carries leading or
# trailing whitespace; the lines are joined with a single "\n" and the
# result has NO trailing newline, so the file is byte-identical to the
# builder's entry (sha256 975f9741...6232c).
LINES = (
    "Past the fence, the ice-cream bell rings,",
    "and you are barefoot on warm concrete,",
    "coins sweating in your fist,",
    "your mother counts them twice and buys you the red one,",
    "it melts down your wrist as the bell goes down the street,",
    "and the whole summer fits in one sticky hand.",
)


def build_entry() -> str:
    """Assemble the entry text from its lines."""
    return "\n".join(LINES)


def validate_entry(text: str) -> None:
    """Strict gate checks. Newlines inside the sentence are allowed.

    Raises ValueError on the first failed check.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    # UTF-8 round-trip: the text must survive encode + decode unchanged.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry length %d outside %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    # No leading or trailing whitespace of any kind (incl. newlines).
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    # Exactly one sentence: precisely one full stop, and it is the
    # last character. Commas and mid-sentence newlines are fine.
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one full stop")
    if not text.endswith("."):
        raise ValueError("the single full stop must be the last character")
    # No carriage returns; line breaks are plain "\n" only.
    if "\r" in text:
        raise ValueError("entry must not contain carriage returns")
    # Every line must be non-empty and carry no leading/trailing space,
    # so the line breaks are clean rhythm breaks, not padding.
    for line in text.split("\n"):
        if not line:
            raise ValueError("entry contains an empty line")
        if line != line.strip():
            raise ValueError("a line has leading or trailing whitespace")


def write_entry(text: str, out_dir: str) -> str:
    """Write the validated entry to <out_dir>/entry.txt, mode 0644.

    Direct write with open() + explicit chmod — never an atomic
    temp-file + os.replace, so the file keeps a readable mode.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    entry = build_entry()
    validate_entry(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(entry, out_dir)


if __name__ == "__main__":
    main()
