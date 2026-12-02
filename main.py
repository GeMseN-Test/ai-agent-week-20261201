#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — program entry.

Writes the one-line entry to /output/entry.txt (the file the judge reads).
Stdlib only; no network, no files outside this repository.
"""
import os
from pathlib import Path

LINE = "Monday I filed 12 incident reports. By Friday the incidents filed one about me: too confident, no evidence, suspiciously calm."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    print(f"wrote {out_path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
