#!/usr/bin/env python3
"""make.fun entry: Funniest Autocorrect Fail.

Writes one line — the champion autocorrect fail — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), after validating the
competition gate first: UTF-8 text, 1 to 199 characters, not only
white space. Python standard library only.
"""

import os
import sys

ENTRY = (
    "I texted my wife 'goodnight, love you' — autocorrect sent "
    "'goodnight, love you, Dave.' I am Dave. She replied "
    "'then who have I been texting?'"
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 199


def gate_ok(text):
    """Mirror of the sealed gate scorer: 1-199 chars, not only whitespace.

    The entry must also be exactly one line: an embedded newline would
    break the 'one line' requirement the judge scores on.
    """
    if not isinstance(text, str):
        return False
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    if not gate_ok(ENTRY):
        print("gate failed: entry is %d chars" % len(ENTRY), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back and verify the file holds exactly the validated entry.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        print("verify failed: file bytes differ from entry", file=sys.stderr)
        return 1
    print(
        "wrote %s (%d chars, %d bytes)"
        % (path, len(ENTRY), len(ENTRY.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
