"""Best One Line of Python — make.fun entry.

Writes one line of Python to /output/entry.txt. The line turns a row of
numbers typed on stdin into a sparkline chart — a tiny terminal data-viz
tool, in a single line.

The entry: read numbers from stdin, scale them to eight block characters,
and print the chart. Paste "3 1 4 1 5 9 2 6" and get a skyline back.
"""

import os

MAX_CHARS = 500
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "print(''.join('\u2581\u2582\u2583\u2584\u2585\u2586\u2587\u2588'[int((v-min(a))/(max(a)-min(a) or 1)*7)] "
    "for v in a) if (a:=[float(s) for s in input().split()]) else '')"
)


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
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
