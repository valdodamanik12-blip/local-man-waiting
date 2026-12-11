"""Funniest One-Line Excuse for Being Late.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

LINE = (
    "Sorry I'm late \u2014 a tour group was photographing my front door, "
    "so I'm now in 400 vacation albums as 'Local Man, Waiting.'"
)


def main() -> None:
    # Gate: one line, 1-200 characters, not only white space.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
