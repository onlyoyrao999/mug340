#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

Writes one text message (under 160 characters) to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output): an empty desk mug texting
its owner at 3 PM to beg for an afternoon refill.
"""

import os

TEXT = (
    "hi. it's 3pm, your mug is empty, and i've held nothing but your "
    "9am optimism for six hours. refill me before i tell the kettle everything."
)


def main():
    assert 1 <= len(TEXT) <= 160
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
