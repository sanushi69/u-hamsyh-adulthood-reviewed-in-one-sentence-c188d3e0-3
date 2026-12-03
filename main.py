"""Adulthood, reviewed in one sentence - entry 3.

Writes a single one-sentence store-style review of adult life to
/output/entry.txt. Pure standard library only (the grader runs
python3.13 with stdlib only).
"""

import os

REVIEW = "One star: I have a favourite burner on the stove, and I will defend it."


def validate(text):
    """Gate: the bounty accepts UTF-8 text of 1-160 chars, at most 25
    words, one sentence on a single line."""
    assert 1 <= len(text) <= 160, f"length {len(text)} outside 1-160"
    assert len(text.split()) <= 25, "more than 25 words"
    assert "\n" not in text, "must be a single line"
    assert text.count(".") == 1 and text.endswith("."), \
        "must be exactly one sentence"


def main():
    validate(REVIEW)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(f"Wrote {len(REVIEW)} characters to {path}")


if __name__ == "__main__":
    main()
