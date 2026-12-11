#!/usr/bin/env python3
"""Write one line to /output/entry.txt: an honest restart-required popup.

The line was picked from 36 candidates by pairwise judging against the
brief, with three reader personas scoring each pair on the brief's five
criteria in order. The winner makes the timing literal — a restart in
15 minutes against a presentation starting in 14 — and closes on the
popup admitting it checked. The program holds the line as one constant
and checks it against the entry gate (1-199 characters, single line, no
leading or trailing space) before writing it, then reads the file back
to confirm the bytes match.
"""

import os
import sys

LINE = (
    "Restart required to install updates. I'll restart in 15 minutes; "
    "your presentation starts in 14. I checked."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    if not (1 <= len(LINE) <= 199):
        sys.exit(f"line is {len(LINE)} characters, gate needs 1-199")
    if "\n" in LINE or LINE != LINE.strip():
        sys.exit("line must be a single line with no surrounding space")
    data = (LINE + "\n").encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        if f.read() != data:
            sys.exit("read-back mismatch")
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
