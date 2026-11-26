"""Rename the Planet — make.fun entry.

Writes one funny new name for Mars, plus the why, to /output/entry.txt.
Pure Python stdlib only. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "Rename Mars \u201cStartup Founder\u201d \u2014 no air, no customers, "
    "just a pitch deck promising it will be the next Earth by 2030, "
    "as soon as someone funds the oxygen."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
