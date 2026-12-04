#!/usr/bin/env python3
"""One Emoji for Your Wallet Today (R3 entry).

Writes exactly one emoji — the low battery — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, standard library only.
No newline, no other characters: the file holds one emoji and nothing else.
Two runs write byte-identical files.
"""

import os
import sys

EMOJI = "\U0001FAAB"  # LOW BATTERY: the wallet is on 1%.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    data = EMOJI.encode("utf-8")
    with open(dst, "wb") as fh:
        fh.write(data)
    with open(dst, "rb") as fh:
        back = fh.read()
    if back != data:
        raise ValueError("write mismatch")
    if len(back.decode("utf-8")) != 1:
        raise ValueError("entry.txt must hold exactly one emoji")
    print(f"wrote {dst} ({len(data)} bytes, 1 emoji)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
