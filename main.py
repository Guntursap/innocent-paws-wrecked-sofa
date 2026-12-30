#!/usr/bin/env python3
"""Write the entry image to the grader's output folder.

The picture: an orange tabby sitting beside a teal sofa, both front paws
raised to show clean pink toe beans and a face of complete innocence --
while the seat cushion is raked open, a cat-shaped dent is pressed into
it, a toppled cushion spills stuffing across the rug, fur covers every
surface, one loose thread runs from the torn cushion to the cat's raised
paw, and a clump of stuffing clings to its cheek. The face says one
story; the sofa, and the thread, say another.
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576  # the gate: at most 1 MiB
MAGICS = (b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n")  # JPEG or PNG


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        head = fh.read(8)
    size = os.path.getsize(source)
    if not any(head.startswith(magic) for magic in MAGICS):
        print("entry.png is not a JPEG or PNG", file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
