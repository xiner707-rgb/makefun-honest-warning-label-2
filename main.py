#!/usr/bin/env python3
"""Emit a one-line warning label for a human being.

The label is written, with no trailing newline, to ``entry.txt`` in the
directory named by the MAKEFUN_OUTPUT_DIR environment variable
(default ``/output``). The output directory is created when missing.
"""

import os
from pathlib import Path

LABEL = (
    "Warning: Handle ego with care; will overthink a thumbs-up emoji, "
    "rehearse phone calls in the shower, and call it 'being productive'."
)


def main() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LABEL, encoding="utf-8")


if __name__ == "__main__":
    main()
