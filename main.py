"""make.fun entry for news-image-20261203.

The entry is a single poster image (entry.png, 819x1024) summarising the
world news of Thursday 3 December 2026. The judging harness runs this
program and expects the image at <output dir>/entry.png, so all we do is
copy the committed image there. The copy is byte-for-byte, which keeps the
program deterministic across repeated runs.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def output_dir() -> str:
    """Pick the output directory the harness points us at."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, IMAGE_NAME)
    shutil.copyfile(source, dest)
    # Guard against a truncated copy: the poster must arrive whole.
    if os.path.getsize(dest) != os.path.getsize(source):
        print(f"copy size mismatch: {dest}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
