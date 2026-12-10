"""A one-sentence developer horror story.

The scare here is not a failed backup but a perfect one: the restore
is so faithful that it brings back the very moment of destruction,
complete with the query that is still deleting production.
"""

import os

STORY = (
    "At 03:14 I wiped production to prove our 412 backups worked, "
    "and they did \u2014 the restore brought it back exactly as it was "
    "the second before, including the query still deleting it."
)


def main() -> None:
    text = STORY
    assert 1 <= len(text) <= 200
    assert text.count(".") == 1 and text.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
