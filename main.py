#!/usr/bin/env python3
"""Restart Required popup entry program for make.fun.

Version 4, Dana gets it at 5:04 (final pick): a revision of
version 3 that finishes the arithmetic out loud. Friday
4:58 p.m., Dana from Finance opens the file at 5:00, the
restart takes 6 minutes, so the file reaches Dana at 5:04:
four numbers the reader can check against each other, and
the last one lands on a named person at the worst minute of
her week. Version 3 left the sum to the reader; stating
5:04 makes the popup itself do the accusing, which is the
honest part. The second button keeps the choice explicit:
restart, or let Dana wait.
"""

EXCUSE = (
    "It's Friday, 4:58 p.m. Dana from Finance opens your "
    "file at 5:00. Restarting takes 6 minutes, so Dana "
    "gets it at 5:04. [Restart] [Let Dana wait]"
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
