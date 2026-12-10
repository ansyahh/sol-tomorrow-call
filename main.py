#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (Thursday 11 Dec 2026) plus the single catalyst behind it.

The call: SOL slides to $58.50 tomorrow. The catalyst is Thursday's hot
US CPI print, which keeps the Fed's two-more-hikes path alive after its
25bp hike on 9 Dec 2026, forcing the leveraged longs who chased the
$63.27 high to unwind into the $58.50 level.
"""

LINE = (
    "SOL slides to $58.50 tomorrow as Thursday's hot CPI print keeps "
    "the Fed's two-more-hikes path alive, forcing leveraged longs who "
    "chased $63.27 to unwind."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line against the bounty gate before writing it."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, must be 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    for required in ("$58.50", "tomorrow", "CPI"):
        if required not in line:
            raise ValueError(f"line must contain {required!r}")


def main() -> None:
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise ValueError("written file does not match the line")
    print(f"Wrote {len(LINE)}-character line to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
