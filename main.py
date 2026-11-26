"""Deadpan forecast for Quibbleton, a city that does not exist.

Writes one weather line to /output/entry.txt (the make.fun
program/v1 artifact), honouring MAKEFUN_OUTPUT_DIR when set.
Standard library only; no network, no files read.
"""

import os

TEXT = (
    "In Quibbleton, expect a high of 21 degrees with light rain "
    "falling sideways, and a 60 percent chance the puddles file "
    "a formal complaint by noon."
)


def output_dir():
    """Where the entry text goes: the harness dir, else /output."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
