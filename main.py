"""Quantum One-Liner Sprint entry.

Writes one funny line a quantum computer would say to /output/entry.txt.
The line: a quantum computer that solved the problem in every universe at
once, then lost the answer to decoherence before anyone could read it.
The line is exactly 103 characters, inside the 1-280 gate, written with
no trailing newline so the file is byte-identical to the line itself.
"""

import os

LINE = "I solved your problem in every universe at once, then decoherence hit and I forgot which one was yours."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
