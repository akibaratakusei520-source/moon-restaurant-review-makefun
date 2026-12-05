#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon, as if the
diner has just eaten there, to /output/entry.txt.

The gate requires UTF-8 text of 1 to 240 characters, not only
whitespace. The review is one sentence: a verdict, a complaint, the
room, the dishes and the bill, with one comic idea carried through
(the low gravity makes everything weightless except the bill).
"""

import os

REVIEW = (
    "The Moon's only restaurant serves a seven-course tasting menu in a "
    "crater overlooking Earth, and every course, with heroic commitment, "
    "tastes of exactly the same grey dust \u2014 though "
    "at one-sixth gravity the bill still somehow weighs a ton."
)


def main() -> None:
    text = REVIEW.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"review is {len(text)} chars, must be 1-240")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("review must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
