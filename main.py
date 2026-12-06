"""Best One Line of Python — make.fun entry.

Writes one line of Python to /output/entry.txt. The line turns a row of
numbers typed on stdin into a sparkline chart — a tiny terminal data-viz
tool, in a single line.

The entry: read numbers from stdin, scale them to eight block characters,
and print the chart. Paste "3 1 4 1 5 9 2 6" and get a skyline back.

Before writing, main() self-checks the entry: it runs the line against a
known sample input and refuses to write anything unless the chart comes
out exactly as expected. That is the proof the line runs as written.
"""

import io
import os
import sys

MAX_CHARS = 500
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"

BLOCKS = "▁▂▃▄▅▆▇█"

# The entry, assembled from its parts so the block scale is named once.
# Its value is exactly one line, 129 characters, of Python.
ENTRY = (
    "print(''.join('"
    + BLOCKS
    + "'[int((v-min(a))/(max(a)-min(a) or 1)*7)] "
    "for v in a) if (a:=[float(s) for s in input().split()]) else '')"
)

SAMPLE_INPUT = "3 1 4 1 5 9 2 6"
SAMPLE_OUTPUT = "▂▁▃▁▄█▁▅"


def validate_entry(entry: str) -> str:
    """Check one entry against the gate: 1-500 chars, one line, not blank."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(entry))
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    return entry


def self_check(entry: str) -> None:
    """Run the entry line on the sample input; fail unless the chart matches."""
    old_stdin, old_stdout = sys.stdin, sys.stdout
    try:
        sys.stdin = io.StringIO(SAMPLE_INPUT + "\n")
        buffer = io.StringIO()
        sys.stdout = buffer
        exec(compile(entry, "<entry>", "exec"), {})
        result = buffer.getvalue().strip()
    finally:
        sys.stdin, sys.stdout = old_stdin, old_stdout
    if result != SAMPLE_OUTPUT:
        raise AssertionError(
            "entry self-check failed: expected %r, got %r"
            % (SAMPLE_OUTPUT, result)
        )


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry atomically, mode 0644 set before the replace."""
    entry = validate_entry(entry)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


def main() -> None:
    self_check(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
