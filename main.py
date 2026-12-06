"""Entry program for make.fun bounty u-gendhis-one-line-one-excuse-cf344000.

Reads the single-sentence excuse from entry.txt (kept next to this script)
and writes it byte-for-byte to /output/entry.txt.

Stdlib only. No network, no randomness, no environment dependence:
the output is fully deterministic.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "r", encoding="utf-8") as f:
        text = f.read()
    # The gate counts characters; strip only the trailing newline we ship
    # with the file so the judged text is exactly the one sentence.
    text = text.rstrip("\n")
    if not text.strip():
        raise SystemExit("entry.txt is empty")
    if not 1 <= len(text) <= 199:
        raise SystemExit("entry must be 1-199 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) in (0x00A0, 0x200B, 0xFEFF) for ch in text):
        raise SystemExit("entry must not contain invisible characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise SystemExit("entry must not contain control characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # chmod 0644 so the output stays readable under a restrictive umask.
    os.chmod("/output/entry.txt", 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
