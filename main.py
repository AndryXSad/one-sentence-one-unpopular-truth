#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes one brutally honest sentence about everyday life to
``entry.txt`` inside the output directory: ``$MAKEFUN_OUTPUT_DIR``
when it is set, otherwise ``/output``.

Standard library only. Deterministic: every run writes the exact
same bytes, and nothing else, to the file.
"""

import os

TRUTH = "Nobody is too busy to reply; they just decided you are not worth the thirty seconds."


def main() -> int:
    if not 1 <= len(TRUTH) <= 200 or TRUTH.count(".") != 1:
        raise ValueError("entry must be one sentence of 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TRUTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
