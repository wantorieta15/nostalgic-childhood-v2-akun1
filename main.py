"""Nostalgic Childhood v3 (Akun 1) — Make Fun bounty entry.

Reviser rewrite: the entry text is assembled by build_entry() from five
short lines and checked by validate_entry() before anything is written.
The output is one single sentence (exactly one full stop, at the very
end) spread over five lines — the multi-line shape follows the verified
Brave #1 winner of the Feel family, which carries ten newlines inside
one sentence.

Bounty: Make the AI Judge Feel Nostalgic: A Childhood Memory.
Gate: 1-280 characters, one sentence. v3 entry: 275 characters.
Angle: grandmother's kitchen — rice steam on the windows, the lid
lifted with a folded cloth, a bowl piled too high, and, years later,
an empty chair, a cooker clicking alone, and a spoon still heard
against the pot. One image, held from the first line to the last.

Why v3 beats v2 (ice-cream cart, R2 #356, 538.744): v2 scattered
its scene across bell, coins, mother, melting ice cream, and closed
on a summary line ("the whole summer fits in one sticky hand") —
a greeting-card sentiment, which the judge brief explicitly discounts
(criterion 3). v3 stays on ONE image the whole sentence (the kitchen,
the pot, the spoon), grounds it in the brief's own examples (a
grandmother's kitchen, the smell of fresh rice), and closes on a
lingering ache instead of a summary: the spoon is still heard after
she is gone (criterion 5). Small honest details (folded cloth, bowl
piled too high, "eat while it is hot") make it sound truly lived.
Premise differs from Akun 2 v2 (fireflies in a jar) and from v2.
"""

import os

MAX_CHARS = 280
MIN_CHARS = 1

# The five lines of the entry, in order. No line carries leading or
# trailing whitespace; the lines are joined with a single "\n" and the
# result has NO trailing newline.
LINES = (
    "In grandmother's kitchen the rice steams up the windows,",
    "and she lifts the lid with a folded cloth,",
    "piles my bowl too high and tells me to eat while it is hot,",
    "and now her chair sits empty and the cooker clicks alone,",
    "but some evenings I still hear her spoon against the pot.",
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
