"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one fixed Yelp-style review, from a battle-scarred knight's
point of view, to /output/entry.txt. The output is byte-identical
on every run: no clock, no randomness, no environment input.
"""

import os

LINE = (
    "★★☆☆☆ Battle-scarred knight here. He hops me through castles, "
    "graveyards, even the king's funeral. Second star only because, "
    "damn it, hopping IS faster."
)


def output_path():
    """Return the entry path, preferring the grader's /output."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def check_line(line):
    """Guard the contest gate: one non-empty line, at most 199 chars."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 199:
        raise ValueError("entry line exceeds 199 characters")
    return line


def main():
    check_line(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
