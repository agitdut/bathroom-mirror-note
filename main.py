"""Write a single bathroom-mirror note to the entry file.

The grader reads /output/entry.txt, so that path is tried first. When it
is not writable (for example during a local test run), the same bytes are
written to ./entry.txt instead. The line is a fixed constant, so every
run produces byte-identical output.
"""

import os

NOTE = "Morning, gorgeous. Yes, even with toothpaste on your chin. Especially then."
MAX_CHARS = 140


def render() -> str:
    """Return the note as a single newline-terminated line."""
    if not 1 <= len(NOTE) <= MAX_CHARS or "\n" in NOTE:
        raise ValueError("note must be one line of 1-140 characters")
    return NOTE + "\n"


def write_entry(path: str) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(render())


def main() -> None:
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry(os.path.join(os.getcwd(), "entry.txt"))


if __name__ == "__main__":
    main()
