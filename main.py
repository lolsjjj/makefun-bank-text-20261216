#!/usr/bin/env python3
"""Copy the validated one-line entry to the make.fun output directory.

Standard library only. The entry file is resolved relative to this script,
so the program works from any current working directory and with a
read-only repository checkout. The output is fsynced and verified to be
byte-identical to the source before success is reported.
"""

import os
import sys
from pathlib import Path


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def validate(data: bytes) -> str | None:
    """Return an error message if *data* is not a valid entry, else None."""
    if not data:
        return "entry.txt is empty"
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        return f"entry.txt is not valid UTF-8: {exc}"
    if text.startswith("\ufeff"):
        return "entry.txt must not start with a byte-order mark"

    # Accept one optional trailing newline (LF or CRLF); anything else that
    # would make this more than a single line is rejected below.
    line = text
    if line.endswith("\r\n"):
        line = line[:-2]
    elif line.endswith("\n"):
        line = line[:-1]

    if "\n" in line or "\r" in line:
        return "entry.txt must contain a single line"
    if not 1 <= len(line) <= 179:
        return "entry line must be 1-179 characters"
    if not line.strip():
        return "entry line must not be blank"
    for char in line:
        code = ord(char)
        # Reject C0 and C1 control characters and DEL; tab is allowed.
        if char != "\t" and (code < 32 or 127 <= code <= 159):
            return "entry line contains a control character"
    return None


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.txt"
    try:
        data = source.read_bytes()
    except OSError as exc:
        return fail(f"cannot read entry.txt: {exc}")

    problem = validate(data)
    if problem is not None:
        return fail(problem)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination = output_dir / "entry.txt"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        with destination.open("wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        # Best-effort directory fsync so the new file name is durable too;
        # some filesystems do not support it, and that is not fatal.
        try:
            dir_fd = os.open(output_dir, os.O_RDONLY)
            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)
        except OSError:
            pass
        written = destination.read_bytes()
    except OSError as exc:
        return fail(f"cannot write output entry.txt: {exc}")

    if not written:
        return fail("output entry.txt is empty")
    if written != data:
        return fail("output entry.txt is not byte-identical to the source")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
