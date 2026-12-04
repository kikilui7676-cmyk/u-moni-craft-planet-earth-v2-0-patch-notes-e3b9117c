#!/usr/bin/env python3
"""Planet Earth v2.0 patch notes — entry writer (stdlib only).

Writes the single winning patch-note line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: same bytes on every run, no trailing newline, no clock.
"""

import os
import sys


PATCH_LINE = (
    "Patch: removed the extra Tuesday. "
    "Weeks now contain exactly one Tuesday, as documented."
)

MAX_CHARS = 199


def _entry_text() -> str:
    """The patch-note line, exactly as submitted (no trailing newline)."""
    return PATCH_LINE


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    line = _entry_text()
    if len(line) > MAX_CHARS:
        print(f"entry too long: {len(line)} > {MAX_CHARS}", file=sys.stderr)
        return 2
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
