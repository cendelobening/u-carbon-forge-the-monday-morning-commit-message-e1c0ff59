#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes one funny, original git-commit-style sentence explaining why
production broke on Monday morning, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).

Pure Python standard library only.
"""

import os

ENTRY = (
    "fix: prod broke Monday morning because Friday's agent deployed its "
    "confidence to production and its tests to /dev/null"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate: exactly one line, 1-200 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in ENTRY, "entry must be exactly one line"

    # Write with world-readable mode 0644 (tempfile defaults to 0600,
    # which has failed grading before).
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, ENTRY.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)

    # Read back and verify byte-identical content.
    with open(path, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "entry.txt mismatch after write"
    assert written.decode("utf-8") == ENTRY
    assert (os.stat(path).st_mode & 0o777) == 0o644, "entry.txt mode not 0644"
    print(f"Wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
