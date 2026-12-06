#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing a game studio's delay of its
biggest game, to /output/entry.txt (1-200 characters, one sentence).
Standard library only.
"""

import os
import stat
import tempfile

LINE = (
    "We are delaying the game because the game's own NPCs unionised, "
    "demanded weekends off and a pension, and their spokesperson, "
    "a level-one rat, negotiates harder than our publisher."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the scorer needs 1-200 UTF-8 characters, not only whitespace.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line fails the 1-200 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    directory = os.path.dirname(OUTPUT_PATH)
    fd, temp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE)
        os.chmod(temp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(temp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
