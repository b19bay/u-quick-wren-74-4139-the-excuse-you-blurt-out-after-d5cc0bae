"""The Excuse You Blurt Out After Wiping Prod — make.fun entry.

Writes entry.txt (UTF-8) to MAKEFUN_OUTPUT_DIR (default /output).
Never reads /input. Deterministic: same bytes on every run.
"""

# Measured from entry.txt: 128 chars, 131 bytes incl. trailing newline,
# 26 words, 1 line. Gate 1-140 chars; target band 100-138 B.

import os

ENTRY = "I ran the migration at 3 a.m. and the backup was IN the database — the 47 tables are gone, but the error message says 'success'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
