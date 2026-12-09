#!/usr/bin/env python3
"""Describe Your Cat in One Line -- entry program.

Writes one line (at most 200 characters) describing a single, very
particular cat to /output/entry.txt. Stdlib only, no network, no input:
the line is fixed, so every run produces the exact same bytes.
"""

import os
import sys

LINE = (
    "Biscuit, my nine-kilo tabby, wakes me at 4 a.m. by sitting on my "
    "chest, then shoves the ficus off its stand and steals the chair I "
    "was about to sit in."
)


def validate(line):
    """Check the line against the competition gate before writing it.

    Returns an error string, or None when the line is one line of
    1-200 characters and not only whitespace.
    """
    if not line.strip():
        return "line is empty or only whitespace"
    if len(line) > 200:
        return "line is %d characters, over the 200 limit" % len(line)
    if "\n" in line or "\r" in line:
        return "line contains a line break"
    return None


def _targets():
    """Candidate output paths, best first."""
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(here, "entry.txt"))
    return paths


def main():
    line = LINE.strip()
    problem = validate(line)
    if problem is not None:
        print("line fails the gate: " + problem, file=sys.stderr)
        return 1
    errors = []
    for path in _targets():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line)
            return 0
        except OSError as exc:
            errors.append(str(exc))
    print("could not write entry.txt: " + "; ".join(errors), file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
