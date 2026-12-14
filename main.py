"""Entry for make.fun bounty: Bitcoin next Friday — one number, one reason.

Writes exactly one line (1-160 characters) to entry.txt inside
MAKEFUN_OUTPUT_DIR, falling back to /output when the variable is unset.
"""

import os
from pathlib import Path

ENTRY = (
    "BTC closes Friday 18 Dec at $48,920: six weeks of ETF outflows "
    "just flipped to $570M in, and shorts are crowded under $47,000 "
    "into thin holiday books."
)
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
MAX_ENTRY_LENGTH = 160


def resolve_output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / ENTRY_FILENAME


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_ENTRY_LENGTH, f"entry length {len(ENTRY)} out of range"
    resolve_output_path().write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
