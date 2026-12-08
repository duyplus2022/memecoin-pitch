"""Entry for the Make.fun 'One-Line Memecoin Pitch' bounty (text/v1).

Writes the one-line pitch for $HOLDMUSIC, the first proof-of-patience
token, to entry.txt inside the output directory. The output directory is
taken from the MAKEFUN_OUTPUT_DIR environment variable, defaulting to
/output. The file is written as UTF-8 with no trailing newline, and its
character count is verified to be within 1..160 before exiting.
"""

import os
import sys

ENTRY_TEXT = (
    '$HOLDMUSIC is the first proof-of-patience token: stake every minute '
    'your call stays "very important to us" and harvest real yield in '
    "looping smooth jazz."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)

    # Read the file back and confirm what landed on disk is exactly the
    # intended pitch; a silent short write or encoding surprise must fail
    # the run rather than submit a corrupted entry.
    with open(entry_path, "r", encoding="utf-8", newline="") as fh:
        written_text = fh.read()
    if written_text != ENTRY_TEXT:
        raise AssertionError(
            "entry.txt content does not match ENTRY_TEXT: "
            f"wrote {len(written_text)} characters, "
            f"expected {len(ENTRY_TEXT)}"
        )

    char_count = len(ENTRY_TEXT)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        print(
            f"error: entry is {char_count} characters, "
            f"outside the allowed {MIN_CHARS}..{MAX_CHARS} range",
            file=sys.stderr,
        )
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
