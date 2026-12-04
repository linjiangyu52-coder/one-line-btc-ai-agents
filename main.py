"""One Line on Next Week: Bitcoin and AI Agents entry.

The grader runs this file (Python 3, standard library only, no
network) and expects one text at /output/entry.txt: UTF-8 text of
1 to 280 characters, not only white space, a single sentence.

The line itself ships in this repository as entry.txt. This program
only copies it to the required output location and checks the
limits, so the run is deterministic: the same input always produces
the same output.
"""

import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 280


def main():
    with open(SOURCE, "r", encoding="utf-8") as f:
        text = f.read()
    stripped = text.strip()
    if len(stripped) < MIN_CHARS or len(stripped) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(stripped)} characters, outside the 1-280 limit"
        )
    if not stripped:
        raise ValueError("entry is only white space")
    # The competition asks for a single sentence: one idea, one
    # terminal punctuation mark, and no line break inside the line.
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    terminators = sum(stripped.count(c) for c in ".!?")
    if terminators != 1 or stripped[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    # Verify the copy landed intact before reporting success.
    with open(OUTPUT, "r", encoding="utf-8") as f:
        copied = f.read()
    if copied != text:
        raise ValueError("copied output does not match the source text")
    digest = hashlib.sha256(copied.encode("utf-8")).hexdigest()
    print(f"wrote {OUTPUT}: {len(stripped)} characters, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
