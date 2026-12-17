#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

Writes the bundled caption-free picture to the output directory as
entry.png (1024x1024, under 1 MiB). The gag: a frantic twin-bell
alarm clock has tried the feather duster, the party horn, a splash
of water, a rubber duck and a cymbal — and the orange cat, earmuffs
on and belly up, has not so much as twitched.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "wake-cat.png")


def output_dir() -> str:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen if chosen else "/output"


def main() -> int:
    if not os.path.isfile(PICTURE):
        print(f"missing bundled picture: {PICTURE}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(PICTURE, dest)
    size = os.path.getsize(dest)
    if size > 1_048_576:  # the gate's 1 MiB ceiling
        print(f"entry.png too large: {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
