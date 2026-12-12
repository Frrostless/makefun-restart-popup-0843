#!/usr/bin/env python3
"""Restart Required popup entry program for make.fun.

Version 3, Dana waits: the popup names the person who will
pay for the restart. It is Friday at 4:58 p.m., Dana from
Finance opens the file at 5:00, and the restart needs 6
minutes, so the arithmetic already convicts the popup: the
deadline belongs to Dana, not to the user. The second button
makes the user choose Dana's wait out loud.
"""

EXCUSE = (
    "It's Friday, 4:58 p.m. Dana from Finance opens your "
    "file at 5:00. Restarting takes 6 minutes. [Restart] "
    "[Let Dana wait]"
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
