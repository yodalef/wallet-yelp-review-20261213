"""Entry program: emits the wallet's one-line Yelp review.

The competition gate allows 1 to 199 characters of UTF-8 text in
/output/entry.txt, so this script keeps the line in one place,
checks its length, and writes it out.
"""

import os
import sys

# The review itself, in the wallet's tired first-person voice.
# Two stars felt generous; the fondness is doing the extra work.
REVIEW_LINE = (
    "★★☆☆☆ Three years paying Duolingo $12.99 a month to threaten him "
    "in Spanish, and the one phrase he's mastered is 'mañana' — "
    "which he says to me every payday."
)

CHAR_CEILING = 199


def emit(text):
    """Validate the line, then write it where the grader looks."""
    if not 1 <= len(text) <= CHAR_CEILING:
        sys.exit(f"line is {len(text)} chars; ceiling is {CHAR_CEILING}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    emit(REVIEW_LINE)
