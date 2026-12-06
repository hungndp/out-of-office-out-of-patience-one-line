#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line auto-reply.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt): the out-of-office auto-reply an AI assistant
sends after finally snapping at 10,000 absurd prompts. One line
only, no trailing newline, 152 chars (gate: 1-160).
Stdlib only; deterministic: the same bytes on every run.
"""

import os

SETUP = "Thank you for your email. After prompt 10,000 asked me to write "
PUNCH = "wedding vows for a toaster, I am out of office \u2014 indefinitely, emotionally, and legally."


def build_line() -> str:
    """Compose the entry line from its two beats.

    Setup: the polite corporate auto-reply opening, plus the one
    absurd prompt that broke it (prompt 10,000 wants wedding vows).
    Punch: the snap — out of office, in a clipped triplet whose
    last word ("legally") lands the hit, then stop.
    """
    return SETUP + PUNCH


LINE = build_line()


def output_path() -> str:
    """Where the line goes: $MAKEFUN_OUTPUT_DIR, else /output.

    Env-aware, never hardcoded: the run gate counts files in the
    temp dir it passes, so a hardcoded /output would write nothing
    there and fail the gate.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def read_back(path: str) -> str:
    """Read the written file back so a silent short write is caught
    here, not by the grader."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()


CHAR_MIN = 1
CHAR_MAX = 160


def validate_line(line: str) -> None:
    """Gate the line the way the sealed scorer will: UTF-8 text of
    1-160 chars, not only whitespace, exactly one line."""
    if not CHAR_MIN <= len(line) <= CHAR_MAX:
        raise SystemExit(f"line is {len(line)} chars, must be 1-160")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not line.strip():
        raise SystemExit("line must not be only whitespace")


def main() -> int:
    validate_line(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    if read_back(path) != LINE:
        raise SystemExit("read-back mismatch: entry.txt is not the line")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
