#!/usr/bin/env python3
"""Write the one-liner entry for the typing-dots contest.

The line: a mum types for six minutes, sends nothing, and the writer
quietly puts the good biscuits back in the tin — the silence treated
as a catering decision.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Mum typed for six minutes, then nothing, so I put the good "
    "biscuits back in the tin \u2014 hope, in my house, has a catering policy."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE, "entry must be a single line"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Clear only the contents, never the directory itself: /output may
    # be a mount point in the grader sandbox.
    for child in output_dir.iterdir():
        if child.is_file() or child.is_symlink():
            child.unlink()

    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    # Round-trip check: what landed on disk must be exactly the one
    # line the gate will read, nothing more.
    written = entry.read_text(encoding="utf-8").splitlines()
    assert written == [LINE], f"entry.txt mismatch: {written!r}"


if __name__ == "__main__":
    main()
