"""make.fun entry: The Moon's Review of Earth, one line.

Writes exactly one text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
no trailing newline, UTF-8, 1-140 characters, mode 0644. Deterministic,
standard library only, no network, no input.
"""

import os
import stat

# The line in the Moon's voice: the tides it pulls for four billion years,
# the love songs and the planted flag it got in return, and a star rating
# that splits the oceans from their tenants. 126 characters.
LINE = (
    "Four billion years pulling your tides, and all I got was a love song "
    "and a flag. The oceans earn five stars; the tenants, two."
)

# The competition gate, checked at runtime so a later edit to LINE fails
# loudly instead of silently writing an invalid entry: 1-140 UTF-8 chars,
# not whitespace-only, no trailing newline.
if not 1 <= len(LINE) <= 140:
    raise ValueError("entry text must be 1-140 characters")
if not LINE.strip():
    raise ValueError("entry text must not be whitespace-only")
if "\n" in LINE:
    raise ValueError("entry text must not contain a newline")
LINE.encode("utf-8")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
