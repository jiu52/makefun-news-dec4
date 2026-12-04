# This program copies the bundled image unchanged.
"""Write the 4 December 2026 news front page in the make.fun sandbox.

Reads the finished 1024x1024 PNG beside this file and writes it to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR for local testing).
Standard library only, deterministic: the output bytes are exactly the
bundled image bytes, so two runs are byte-identical.
No network, no clock, no randomness: the same input always gives the
same output file, byte for byte.
"""

import os
from pathlib import Path


def main():
    image = Path(__file__).with_name("entry.png").read_bytes()
    if not image.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG file")
    if len(image) > 1_048_576:
        raise ValueError("entry.png exceeds the 1 MiB limit")
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.png").write_bytes(image)


if __name__ == "__main__":
    main()
