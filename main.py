#!/usr/bin/env python3
"""make.fun bounty: Sum up 5 December's world news in one image.

The submitted program. It writes one image to /output/entry.png
(or to the path given as the first argument, for local testing).

It only copies the bundled image.png, byte for byte: no network,
no clock, no randomness, no fonts needed in the sandbox, so every
run writes exactly the same bytes.

image.png was produced locally by generate_image.py (Pillow +
DejaVu Sans) from the six world stories reported on 5 December 2026.
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "image.png"


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
