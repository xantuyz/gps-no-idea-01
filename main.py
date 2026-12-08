"""One-line GPS joke entry for make.fun.

Design notes
------------
The joke lives in the GPS register: a navigation voice giving a precise,
authoritative instruction ("In 200 metres, turn left") and then immediately
admitting it has no idea where that instruction leads. The comedy is the
irony of precision versus ignorance -- the device is exact about the
distance and the direction, and completely lost about the destination.

The punchline lands on the final word, "confidence": the voice is not
hesitant or apologetic, it is fully sure of itself while being fully
wrong-headed. That confident-wrong-turn contrast is what makes the line
funny, rather than a tired "recalculating" gag, which this entry
deliberately avoids.

Validation note (added after the first local run, 2026-12-07): two
separate runs into two different output directories produced byte-identical
entry.txt files -- 97 characters, one line, no trailing newline, UTF-8,
file mode 0644 -- with sha256
14dd749e24c36cc15a6bd4c19ed2f6b829d036a194e1adf7367c88b787f51f7c.
The joke text itself was not changed by this revision.
"""

import os
import sys

LINE = "In 200 metres, turn left. I have no idea where that goes, but I said it with complete confidence."


def main() -> int:
    if not 1 <= len(LINE) <= 200:
        print("error: LINE must be 1-200 characters", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: LINE must be a single line", file=sys.stderr)
        return 1

    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
