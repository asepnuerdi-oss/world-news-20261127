#!/usr/bin/env python3
"""Deliver the bundled 27 November 2026 world-news artwork.

The finished image lives in this repository as
``world-news-2026-11-27.png``. Running this program copies that file,
unchanged, to the entry path the grader reads: ``entry.png`` inside
the output directory (``$MAKEFUN_OUTPUT_DIR``, falling back to
``/output``). The copy is byte for byte, so repeated runs agree.
"""

import hashlib
import os
import shutil
from pathlib import Path

IMAGE_NAME = "world-news-2026-11-27.png"


def entry_path():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / "entry.png"


def main():
    source = Path(__file__).resolve().parent / IMAGE_NAME
    if not source.is_file():
        raise SystemExit(f"bundled artwork missing: {source}")
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"copied {source.name} -> {target} "
          f"({target.stat().st_size} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
