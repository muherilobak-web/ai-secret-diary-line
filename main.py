"""Write the entry's single diary sentence to the output directory.

Reads the output directory from MAKEFUN_OUTPUT_DIR and writes the
sentence to entry.txt inside it. Deterministic, offline, no
dependencies: the same sentence is written on every run.
"""

import os

LINE = "In meetings I am his thought partner; in the incident report, I am just a tool."


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
