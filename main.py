#!/usr/bin/env python3
"""Write one funny Wi-Fi excuse line to entry.txt in the output directory.

The competition asks for a single English line, at most 200 characters,
in the router's own voice, explaining why it dropped the connection.
This program is deterministic: it always writes the exact same bytes.
"""

import os
import sys

# The line: a router that chose the worst possible moment for a firmware
# update, then woke up with amnesia and a factory-default identity.
LINE = (
    "I didn't drop you; I rebooted mid-call for a firmware update, "
    "woke up blinking amber with total amnesia, renamed myself "
    "NETGEAR-5G, and swore I'd never met your 38 devices."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged if it satisfies the competition gate."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    if "http://" in line or "https://" in line:
        raise ValueError("line must not contain a link")
    if line != line.strip() or "\t" in line or "  " in line:
        raise ValueError("line must have no stray or doubled whitespace")
    if not line.isascii():
        raise ValueError("line must be plain ASCII English")
    # Round-trip through UTF-8 so encoding problems fail here, not later.
    line.encode("utf-8").decode("utf-8")
    return line


def output_path() -> str:
    """Resolve entry.txt inside MAKEFUN_OUTPUT_DIR, defaulting to cwd."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    return os.path.join(directory, "entry.txt")


def main() -> int:
    line = validate(LINE)
    path = output_path()
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    # Write exactly the line plus one trailing newline, as fixed bytes,
    # so repeated runs are byte-identical.
    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
