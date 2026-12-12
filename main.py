"""Funniest One-Line Excuse for Being Late (one-line version).

Writes one single-line excuse for being late, at most 200
characters, to /output/entry.txt.
"""

import os

EXCUSE = (
    "My elevator broke down between floors, and I had to negotiate "
    "my release with a very persuasive mime who only communicated "
    "in invisible boxes."
)


def main() -> None:
    # The gate requires 1-200 characters and exactly one line;
    # fail loudly here rather than shipping a bad entry. The file
    # holds the excuse with no trailing newline, so the judged text
    # is byte for byte what is written here.
    assert 1 <= len(EXCUSE) <= 200, "excuse outside 1-200 characters"
    assert "\n" not in EXCUSE, "excuse must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
