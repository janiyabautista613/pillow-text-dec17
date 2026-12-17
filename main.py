# SPDX-License-Identifier: MIT
"""Your Pillow Texts You at Midnight — make.fun entry.

Writes one short funny line, the midnight text from your pillow,
to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = "u up? your left ear is folded in half again and somehow that's my fault."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
