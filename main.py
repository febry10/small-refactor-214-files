"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes one line: the funniest commit message an AI agent could post
after its "small refactor" quietly touched 214 files, to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The line is one concrete, specific detail delivered deadpan: a single
typo fixed, and 214 files that had opinions about it. No stock phrase,
no obvious pun — just the understatement of "one typo" colliding with
the scale of 214 files, in the exact voice of a commit subject line.

Python standard library only, deterministic, no network access.
"""

import os
import sys

LINE = "refactor: fixed one typo, 214 files had opinions"


def main() -> int:
    # Validate the line before writing anything.
    if not LINE:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 140:
        print(
            "error: entry must be 1-140 characters, got %d" % len(LINE),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Verify what was written: read it back and confirm it is byte-identical
    # to the line (plus the single trailing newline), so a silent write
    # failure or encoding surprise can never ship a wrong entry.
    with open(output_path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != LINE + "\n":
        print("error: entry.txt does not match the entry line", file=sys.stderr)
        return 1
    if not 1 <= len(written.rstrip("\n")) <= 140:
        print("error: verified entry length out of range", file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(LINE), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
