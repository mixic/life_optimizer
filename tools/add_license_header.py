"""Prepend the GPL-3.0 license header to Rust and Python source files.

The header text matches the project's LICENSE (GNU GPL v3). In Rust it is emitted
as `//` line comments rather than `//!` doc comments on purpose:

  * `//!` is a *doc comment* and must stay contiguous with any following `//!`
    block. Using `//` keeps the header independent of whatever module
    documentation already exists, which every file in this project has.
  * A blank line is inserted after the header so existing `#![...]` inner
    attributes and `//!` module docs keep their positions and semantics.

In Python the same block is emitted with `#`, after the shebang line and the PEP
263 coding line if they exist, and before the module docstring. Comments are not
statements, so `__doc__` and the module docstring keep their place.

Usage:

    py -3 tools/add_license_header.py                # the whole repository
    py -3 tools/add_license_header.py path ...       # files or directories

Idempotent: a file that already contains the copyright line is skipped.
"""

import os
import sys

BODY = [
    "Life Optimizer",
    "Copyright (C) 2026 MILAN NIKOLIC",
    "",
    "This program is free software: you can redistribute it and/or modify",
    "it under the terms of the GNU General Public License as published by",
    "the Free Software Foundation, either version 3 of the License, or",
    "(at your option) any later version.",
    "",
    "This program is distributed in the hope that it will be useful,",
    "but WITHOUT ANY WARRANTY; without even the implied warranty of",
    "MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the",
    "GNU General Public License for more details.",
    "",
    "You should have received a copy of the GNU General Public License",
    "along with this program.  If not, see <https://www.gnu.org/licenses/>.",
]

MARKER = "Copyright (C) 2026 MILAN NIKOLIC"
SUFFIXES = {".rs": "//", ".py": "#"}


def header(prefix):
    return "\n".join((prefix + " " + line).rstrip() for line in BODY) + "\n\n"


def find_sources(paths):
    for path in paths:
        if os.path.isfile(path):
            if os.path.splitext(path)[1] in SUFFIXES:
                yield path
            continue
        for dirpath, dirnames, filenames in os.walk(path):
            # Never touch build output or VCS metadata.
            dirnames[:] = [
                d for d in dirnames
                if d not in {"target", ".git", ".dsh", "__pycache__"}
            ]
            for name in sorted(filenames):
                if os.path.splitext(name)[1] in SUFFIXES:
                    yield os.path.join(dirpath, name)


def python_insert_at(lines):
    """Index at which the header must be inserted: after the shebang and the
    PEP 263 coding line, before everything else."""
    i = 0
    if i < len(lines) and lines[i].startswith("#!"):
        i += 1
    if i < len(lines) and "coding:" in lines[i] and lines[i].lstrip().startswith("#"):
        i += 1
    return i


def main(paths):
    added, skipped = [], []

    for path in find_sources(paths):
        prefix = SUFFIXES[os.path.splitext(path)[1]]
        with open(path, "r", encoding="utf-8", newline="") as fh:
            text = fh.read()

        if MARKER in text:
            skipped.append(path)
            continue

        bom = ""
        if text.startswith("\ufeff"):
            bom, text = "\ufeff", text[1:]

        block = header(prefix)
        if prefix == "#":
            lines = text.splitlines(keepends=True)
            at = python_insert_at(lines)
            head, tail = "".join(lines[:at]), "".join(lines[at:])
            if head and not head.endswith("\n"):
                head += "\n"
            text = head + block + tail
        else:
            text = block + text

        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(bom + text)
        added.append(path)

    print(f"header added : {len(added)}")
    print(f"already had  : {len(skipped)}")
    for p in added:
        print("   +", p)


if __name__ == "__main__":
    main(sys.argv[1:] or ["."])
