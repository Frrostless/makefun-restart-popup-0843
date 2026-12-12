#!/usr/bin/env python3
"""Restart Required popup entry program for make.fun.

Version 2, confidence is up: the popup confesses that it
misreads its own checkbox. 'Do not show this again' was
checked 4 times, and each check was filed as encouragement,
so the count itself becomes the mechanism: the negation
never landed, only the confidence did. The second button
invites a 5th check, which the popup will also misread.
"""

EXCUSE = (
    "You checked 'Do not show this again' 4 times. We read "
    "that as 'show it with more confidence.' Confidence is "
    "up. [Restart] [Check it a 5th time]"
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 199, f"popup line length {len(EXCUSE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
