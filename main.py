#!/usr/bin/env python3
"""Standup Alibi Sprint — write one excuse for missing standup to entry.txt.

The program is fully deterministic: it takes no input, makes no network
calls, uses no clock and no randomness. It writes a single sentence, 1-180
characters, with no trailing newline, to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (or MAKEFUN_OUT), defaulting to
/output, and exits 0.
"""

import os

# The sealed gate scores /output/entry.txt valid only when it is UTF-8 text
# of 1 to 180 characters, not only white space. The program enforces that
# gate itself and refuses to write an entry that could never be judged.
MAX_CHARS = 180

LINE = (
    "My smart speaker misheard 'standup' as a workout command and has had "
    "me doing squats since 8 a.m., so I have technically been standing up "
    "all morning, just not on the call."
)


def main() -> int:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(LINE)} characters; the gate needs 1-{MAX_CHARS}"
        )
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUT")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
