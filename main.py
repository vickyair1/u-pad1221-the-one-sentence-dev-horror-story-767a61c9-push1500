"""The One-Sentence Dev Horror Story — push entry.

Writes one horror story for developers to /output/entry.txt:
exactly one sentence, 179 characters, inside the 1-200 gate.
The scare: a restore test that works perfectly and faithfully
brings back the very query that is still deleting production.
"""

import os

STORY = (
    "At 03:14 I wiped production to prove our 412 backups worked, "
    "and they did — the restore brought it back exactly as it was "
    "the second before, including the query still deleting it."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
