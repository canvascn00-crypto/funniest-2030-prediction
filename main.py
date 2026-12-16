#!/usr/bin/env python3
"""Funniest 2030 Prediction — write the one-line prediction to /output/entry.txt.

Deterministic, standard-library only, no network access. The line is a
single UTF-8 line within the 1-160 character limit.
"""

import os
from pathlib import Path

LINE = "By 2030, Grandma's video calls will start with her AI asking if we've eaten — then Grandma asking if the AI has."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
