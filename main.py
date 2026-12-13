#!/usr/bin/env python3
"""Write one fridge-light one-liner to entry.txt (stdlib only, deterministic)."""
import os
import sys
from pathlib import Path

ENTRY = (
    "I saw you eat your roommate's labeled lasagna with your fingers, "
    "whisper 'just evening it out,' then plan to blame the cat at "
    "breakfast \u2014 I lit your confession."
)


def main() -> int:
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    if not ENTRY.strip():
        raise ValueError("entry is empty")
    if len(ENTRY) > 160:
        raise ValueError(f"entry too long: {len(ENTRY)} > 160")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line")
    if not (1 <= len(ENTRY) <= 160):
        raise ValueError(f"entry length out of gate: {len(ENTRY)}")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").strip()
    if written != ENTRY:
        raise RuntimeError("read-back verification failed")
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
