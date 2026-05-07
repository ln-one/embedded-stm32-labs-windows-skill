#!/usr/bin/env python3
"""Create a zip archive for sharing this skill."""

from __future__ import annotations

import argparse
from pathlib import Path
import zipfile


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(root.parent / f"{root.name}.zip"))
    args = parser.parse_args()

    out = Path(args.out).resolve()
    if out.exists():
        out.unlink()

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in root.rglob("*"):
            if "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            if path.is_file():
                zf.write(path, path.relative_to(root.parent))

    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
