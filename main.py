"""The Moon finally answers back.

Writes one line to /output/entry.txt, in the voice of the Moon replying
at last to the wishes, the howls and the late-night promises of everyone
staring up at it. The line is written with no trailing newline, as a
single line of text.
"""

import os

LINE = (
    "Centuries of wishes, howls, and 2 a.m. promises, and you thought I "
    "was just decoration? I heard every word. The answer is still no. "
    "Goodnight."
)


def main():
    # The gate allows 1 to 240 characters; refuse to write a line that
    # would fail it instead of silently shipping an invalid entry.
    assert 1 <= len(LINE) <= 240, "line must be 1 to 240 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
