#!/usr/bin/env python3
"""Astral Age Sprint: One Minute of Star Magic — make.fun entry.

The contest asks for one minute of star magic in a single line of
text. This entry stages that minute on a rooftop at midnight: the sky
goes quiet, Orion's belt clicks into place like a latch, a meteor
stitches a silver seam across the Dipper's bowl, and for exactly sixty
seconds the sky leans close enough to whisper — then the minute ends,
the stars step back, and the dark keeps the secret. The magic is the
minute itself: brief, specific, and gone before you can hold it.

The house text-micro gate is 1 to 600 UTF-8 characters on exactly one
line with no trailing newline, and the asserts below enforce it before
anything is written. The gate counts characters, not bytes: the entry's
single em dash is one character (three UTF-8 bytes), so the 274-character
line is 276 bytes on disk.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: one minute of star magic — 274 characters, inside the
# 1-600 gate, one line, no trailing newline.
ENTRY = (
    "At 00:00 the rooftop goes quiet, Orion's belt clicks into place "
    "like a latch, a meteor stitches a silver seam across the Dipper's "
    "bowl, and for one whole minute the sky leans close enough to "
    "whisper — then the minute ends, the stars step back, and the dark "
    "keeps the secret."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, outside the 1-600 gate"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert ENTRY.strip(), "entry is only white space"
    # The minute is the point: refuse to ship a line that lost its
    # midnight, its meteor, or its ending.
    for anchor in ("00:00", "Orion's belt", "meteor", "one whole minute"):
        assert anchor in ENTRY, f"entry lost its {anchor} anchor"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
