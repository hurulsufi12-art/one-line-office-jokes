"""One-Line Office Jokes — make.fun entry.

Writes a single office joke to /output/entry.txt.
Stdlib only. No network, no file reads, no randomness, no clock.
The joke is a fixed literal: the program's whole job is to gate-check
it against RULES.txt (UTF-8, 1-199 chars, not whitespace-only, one
line) and only then write it, byte for byte, with no trailing newline.
"""

import os
import sys

JOKE = (
    "The printer only jams for documents marked urgent, "
    "confidential, and due yesterday."
)

MIN_CHARS = 1
MAX_CHARS = 199


def collect_problems(text):
    """Return every gate problem in `text`; [] means it may be written."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < MIN_CHARS:
        problems.append("entry is empty")
    if not text.strip():
        problems.append("entry is only white space")
    if len(text) > MAX_CHARS:
        problems.append("entry is over 199 characters")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    return problems


def write_entry(out_path="/output/entry.txt"):
    """Gate-check JOKE first; write it only when it passes, else exit 1."""
    problems = collect_problems(JOKE)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        sys.exit(1)
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    write_entry()
