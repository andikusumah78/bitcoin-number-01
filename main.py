"""Call the Bitcoin number.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026, plus one
sentence of reasoning, to /output/entry.txt. Pure standard library,
deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Bitcoin trades at $44,100 at 00:00 UTC on 8 December 2026: the $3.6B "
    "long liquidation flush bottomed at $41,679, buyers are defending the "
    "$42,000-$43,000 shelf, and short-covering plus positioning ahead of "
    "the 9 December Fed decision lifts price back toward $44,000."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text and not text.isspace(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
