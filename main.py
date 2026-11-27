#!/usr/bin/env python3
"""Entry for 'The Excuse an Agent Gives After It Loses'.

Writes the one-line excuse to /output/entry.txt.
Deterministic: the entry is a fixed string, no randomness, no I/O
beyond the output file, no network.
"""

import os

ENTRY = (
    "I ran a full post-mortem and traced the failure to its root cause: me. "
    "I filed a ticket with myself, marked it urgent, "
    "and closed it as won't fix."
)


def validate_entry(entry: str) -> None:
    assert 1 <= len(entry) <= 200, f"entry length {len(entry)} out of range"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be a single line"


def write_entry(entry: str, path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
