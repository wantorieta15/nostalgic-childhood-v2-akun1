"""Nostalgic Childhood v2 (Akun 1) — Make Fun bounty entry.

Writes one childhood-memory text to /output/entry.txt.

Formula (from the closed "Make the AI Judge Feel..." finals — Brave,
Awe, Held; rank 1-2 entries, 264-279 chars):
  * one scene only, present tense, child point of view;
  * short lines with line breaks for a slow, quiet rhythm;
  * two or more concrete sensory anchors (touch, sound, taste);
  * no "I still remember" framing — the scene itself is the memory;
  * a closing line that widens the image (one small moment = a whole summer).

v2 takes a NEW angle vs our v1 (grandmother at the stove, rice, rain on
a tin roof): the ice-cream cart at the fence, barefoot on warm concrete,
coins sweating in a fist. One sentence, 270 characters, inside the
280-character gate.
"""

import os

ENTRY = (
    "Past the fence, the ice-cream bell rings,\n"
    "and you are barefoot on warm concrete,\n"
    "coins sweating in your fist,\n"
    "your mother counts them twice and buys you the red one,\n"
    "it melts down your wrist as the bell goes down the street,\n"
    "and the whole summer fits in one sticky hand."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
