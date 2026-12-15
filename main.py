"""One Line, Real Pain: Deploying on a Friday.

Writes a single funny line to /output/entry.txt.
Deterministic: same line on every run.
"""

import os

LINE = (
    "Deploying on Friday is giving Monday a crime scene, then leaving "
    "your fingerprints all over the commit history."
)


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
