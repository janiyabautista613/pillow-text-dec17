# SPDX-License-Identifier: MIT
"""Tests for the pillow-text entry: gate rules from the bounty."""

import os
import subprocess
import sys
from pathlib import Path

import main

REPO = Path(__file__).parent


def test_entry_within_gate() -> None:
    assert 1 <= len(main.ENTRY) <= 140
    assert main.ENTRY.strip()
    assert main.ENTRY.endswith(".")
    assert "\n" not in main.ENTRY


def test_entry_is_pillow_text() -> None:
    lowered = main.ENTRY.lower()
    assert "ear" in lowered  # only a pillow sees this
    assert lowered.startswith("u up?")  # midnight-text voice


def test_program_writes_entry() -> None:
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
        subprocess.run([sys.executable, str(REPO / "main.py")], check=True, env=env)
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    assert written.strip() == main.ENTRY
    assert len(written.strip()) <= 140


if __name__ == "__main__":
    test_entry_within_gate()
    test_entry_is_pillow_text()
    test_program_writes_entry()
    print("all tests passed")
