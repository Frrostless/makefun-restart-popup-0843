#!/usr/bin/env python3
"""Restart Required popup entry program for make.fun.

Version 1, decorative bar: the popup prices its own vagueness.
'a few minutes' gets an opponent number from last time (41),
and 38 of those minutes sat at 99%, so the reader can compute
that the bar only becomes honest at the very end. The second
button offers to watch the decoration, which is the choice the
user was already making.
"""

EXCUSE = (
    "Estimated time: a few minutes. Last time 'a few' was 41, "
    "and 38 of those were at 99%. The bar is decorative until "
    "then. [Restart] [Watch it decorate]"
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
