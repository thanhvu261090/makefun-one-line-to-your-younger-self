"""One Line to Your Younger Self.

Writes the single line I would send back to my younger self to
/output/entry.txt. Standard library only: no imports beyond os/sys.
"""

import os
import sys

LINE = (
    "That good shirt you're saving for a special day? Wear it Tuesday "
    "\u2014 the day you finally do, you'll wish you'd worn it to a "
    "hundred ordinary ones."
)

MAX_CHARS = 200


def problems(text):
    """Return a list of every gate violation in text (empty = valid)."""
    found = []
    if not text or not text.strip():
        found.append("empty or only whitespace")
    if len(text) > MAX_CHARS:
        found.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if "\n" in text.strip():
        found.append("more than one line")
    return found


def main():
    bad = problems(LINE)
    if bad:
        print("entry invalid: " + "; ".join(bad), file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # Read it back and re-check the gate on what is actually on disk,
    # so a write failure or encoding slip cannot pass silently.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        print("entry mismatch after write", file=sys.stderr)
        return 1
    bad = problems(written)
    if bad:
        print("written entry invalid: " + "; ".join(bad), file=sys.stderr)
        return 1
    print(LINE)
    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
