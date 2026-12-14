"""The alarm clock's own excuse, written to /output/entry.txt.

The clock is not broken; it is sulking. It remembers being thrown at
the wall, and it noticed who got the apology. That little grudge —
plus wondering whether it is missed or only the snooze button is —
gives the clock a voice instead of a generic malfunction.
"""

import os

# One line in the clock's voice, inside the 200-character gate.
LINE = (
    "I didn't ring because last time you threw me at the wall, then "
    "apologised to the wall. I needed one morning to see if you'd miss "
    "me, or just the snooze button."
)
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it fits the gate, else raise before writing."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    return text


def main() -> None:
    text = validate(LINE)
    assert len(text) <= MAX_CHARS, "gate check duplicated on purpose"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
