"""Nostalgic Childhood v3b (Akun 1) — Make Fun bounty entry.

Reviser rewrite (v3b): v3 (HEAD b68b422) had to be replaced in full —
its premise, grandmother's kitchen with steaming rice, COLLIDED with
Akun 2's v3, written in parallel ("On Sundays grandmother fries
yesterday's rice in the dented wok..."). Two accounts must never submit
the same premise, so v3 was never submitted and is superseded here.

The entry text is assembled by build_entry() from six short lines and
checked by validate_entry() before anything is written. The output is
one single sentence (exactly one full stop, at the very end) spread over
six lines — the multi-line shape follows the verified Brave #1 winner
of the Feel family (271 chars, 10 real newlines).

Bounty: Make the AI Judge Feel Nostalgic: A Childhood Memory.
Gate: 1-280 characters, one sentence. v3b entry: 261 characters.
Angle (NEW premise, total break from v3 and from every banned one):
rain drumming on the tin roof at night — father turns the old radio
down low, the children lie on the floor counting the leaks, one drop
in the blue bucket, one in the tin cup; the roof is new now, the house
is quiet, but some nights the narrator still listens for that drum.
No grandmother, no kitchen, no rice, no cooking, no ice-cream cart
(A1 v2), no fireflies (A2 v2). One image held from first line to last
(the sound of rain on tin), concrete place + time + sensation (criterion
2), small honest details (blue bucket, tin cup, counting leaks — the
kind of thing that only happens in a real house with a real leaking
roof, criterion 3), and a warm ache that lingers instead of a summary
(the roof is fixed, the house is quiet, yet the listening goes on,
criterion 5). The ache is stronger than v3's: v3 mourned a person who
is gone; v3b mourns a sound that can never come back, because the
leak itself was repaired — the loss is inside the improvement.
Similarity vs Akun 2 v3 (measured before commit): word-Jaccard 0.153
(only generic function words shared) and SequenceMatcher 0.034 —
premises are disjoint: sound of rain on a tin roof vs smell of fried
rice in a kitchen.
"""

import os

MAX_CHARS = 280
MIN_CHARS = 1

# The six lines of the entry, in order. No line carries leading or
# trailing whitespace; the lines are joined with a single "\n" and the
# result has NO trailing newline.
LINES = (
    "When rain drummed on the tin roof at night,",
    "father turned the old radio down low,",
    "and we lay on the floor counting the leaks,",
    "one drop in the blue bucket, one in the tin cup,",
    "the roof is new now, the house is quiet,",
    "but some nights I still listen for that drum.",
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
