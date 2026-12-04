#!/usr/bin/env python3
"""Write the entry text to the output directory for the make.fun gate."""

import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        print(f"error: source file not found: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    stripped = text.strip()
    if not stripped:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in stripped or "\r" in stripped:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(stripped) < 1 or len(stripped) > 200:
        print(f"error: entry length {len(stripped)} outside 1-200", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(stripped + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
