"""Entry for The Funniest One-Line Excuse Your Alarm Clock
Gave for Not Waking You.

Revised draft: gave the clock a paper trail — three exact
ring times, a negotiation each time, a laundry-basket exile —
and let it accept the user's terms and sleep in. The program
validates a one-line, 200-character gate and writes the line
to /output/entry.txt.
"""

import os


MAX_CHARS = 200

ENTRY = (
    "I did wake you at 6:30, 6:39, and 6:48; you negotiated every "
    "time, then threw me in the laundry basket, so I accepted "
    "your terms and slept in."
)


def build_entry() -> str:
    """Return the alarm clock's one-line excuse, in its voice."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: exactly one line, at most 200 chars."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
