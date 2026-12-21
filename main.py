"""Funniest one-line excuse for hitting snooze.

The joke treats the sleepy speaker as mostly blanket, so getting up
would be an unreasonable demand to make of a piece of furniture.
It is phrased as a direct plea to the alarm, because the charm is in
hearing a half-awake person negotiate as if the alarm could relent.
"""

import os


# One sentence only: the plea comes first, then the excuse lands last.
# Revised after testing: the first draft spelled everything out and
# buried the punchline, so this version cuts the connective words,
# uses the blunt "90%" figure, and lets "furniture" arrive sooner.
EXCUSE = (
    "Alarm, please, five more minutes: I'm currently 90% blanket, "
    "and furniture doesn't have to get up for work."
)


def validate(text):
    """Check the gate rules before writing anything."""
    assert 1 <= len(text) <= 200, "entry must be 1 to 200 characters"
    assert text.strip(), "entry must not be only whitespace"
    # A single sentence: one full stop, at the very end.
    assert text.endswith("."), "entry must end with a full stop"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in text, "entry must be one line"
    return text


def main():
    line = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
