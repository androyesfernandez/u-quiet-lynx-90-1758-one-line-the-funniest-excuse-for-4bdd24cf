"""I Respected the Vote — one-line excuse entry.

Writes a single funny excuse for being late to /output/entry.txt.
The line must be between 1 and 140 characters, occupy exactly one
line, and carry no leading or trailing padding.
"""

import os
import sys

ENTRY = (
    "I set five alarms; they unionized overnight, voted for a "
    "later start, and I respected the vote."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(text):
    """Return a list of problems with the candidate entry line."""
    problems = []
    if not isinstance(text, str):
        problems.append("entry must be a string")
        return problems
    if len(text) < MIN_LENGTH:
        problems.append("entry is empty")
    if len(text) > MAX_LENGTH:
        problems.append(f"entry is {len(text)} chars, max is {MAX_LENGTH}")
    if "\n" in text or "\r" in text:
        problems.append("entry must be exactly one line")
    if "\t" in text:
        problems.append("entry must not contain tab characters")
    if text != text.strip():
        problems.append("entry must not have leading/trailing padding")
    return problems


def write_entry(text, path=OUTPUT_PATH):
    """Write the entry as UTF-8 with no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    write_entry(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
