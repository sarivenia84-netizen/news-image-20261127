"""Copy the committed page image to the judge's output directory.

The image is the deliverable; this program places it at /output/entry.png.
"""
from pathlib import Path
import os
import shutil

MAX_BYTES = 1048576

SRC = Path(__file__).resolve().parent / "entry.png"
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if not SRC.is_file():
        raise SystemExit("entry.png missing from repository")
    if SRC.stat().st_size > MAX_BYTES:
        raise SystemExit("entry.png exceeds the 1 MiB limit")
    dest_dir = Path(OUT_DIR)
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copy2(SRC, dest)
    if not dest.is_file():
        raise SystemExit("copy failed")
    print(f"wrote {dest} {dest.stat().st_size} bytes")


if __name__ == "__main__":
    main()