#!/usr/bin/env python3
"""Name the Robot Band — one funny robot band name plus its hit song.

The entry is a single line of text, written to /output/entry.txt (or to
$OUTPUT_PATH when that is set). The whole line must stay under 200
characters: the band name is the latency joke itself, and the hit-song
line is the second laugh on the same joke.
"""

import os
import sys

# The band cannot play live: every note arrives late, so the name of the
# band IS the delay, and the hit single is the note that missed its song.
ENTRY = (
    "The 800-Millisecond Delay \u2014 hit single "
    "'That Note Was for the Last Song' \u2014 "
    "the drummer still hasn't heard the first downbeat."
)

MAX_CHARS = 200


def entry_path():
    """Where the entry text goes.

    $OUTPUT_PATH wins when set; otherwise the harness output directory
    ($MAKEFUN_OUTPUT_DIR, normally /output); otherwise /output/entry.txt.
    """
    direct = os.environ.get("OUTPUT_PATH")
    if direct:
        return direct
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_entry(text):
    """The sealed gate wants UTF-8 text of 1 to 200 characters, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return len(text)


def main():
    os.umask(0o022)
    length = check_entry(ENTRY)
    path = entry_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # The grader collects the output as another user, so the file itself
    # must be world-readable. Only the file is chmodded here, never the
    # output directory (it is root-owned; touching it fails the run).
    os.chmod(path, 0o644)
    print("wrote %d characters to %s" % (length, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
