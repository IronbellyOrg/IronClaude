#!/usr/bin/env python3
"""Scan a comment file for secret-like text before it is posted (issue 963).

    comment_scan.py --file <path>

Prints one line and never the matching text: ``comment scan: ok`` (exit 0) or
``comment scan: secret-like text (<kinds>)`` (exit 1). Exit 2 means the file could
not be read. The patterns are a safety net for the Secrets rule of refs/create.md,
not a proof that a text holds no secret: they cover well-known token shapes, a
``password: value`` style assignment and credentials inside a URL. Standard library
only.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PATTERNS = {
    "github token": r"\bgh[pousr]_[A-Za-z0-9]{20,}|\bgithub_pat_[A-Za-z0-9_]{20,}",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "cloud key": r"\bAKIA[0-9A-Z]{16}\b|\bAIza[0-9A-Za-z_-]{30,}",
    "api token": r"\bsk-[A-Za-z0-9_-]{20,}|\bxox[abprs]-[A-Za-z0-9-]{10,}",
    "assignment": (
        r"(?i)\b(?:password|passwd|passphrase|secret|token|api[_-]?key|apikey)"
        r"(?:\s*[:=]\s*|\s+is\s+)[^\s,;]{4,}"
    ),
    "bearer": r"(?i)\bbearer\s+[A-Za-z0-9._~+/-]{16,}",
    "url credentials": r"://[^/\s:@]+:[^/\s@]+@",
}
_COMPILED = {name: re.compile(rx) for name, rx in PATTERNS.items()}


def kinds_found(text: str) -> list[str]:
    return [name for name, rx in _COMPILED.items() if rx.search(text)]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--file", required=True)
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        print("comment scan: could not read the file")
        return 2
    found = kinds_found(text)
    if not found:
        print("comment scan: ok")
        return 0
    print(f"comment scan: secret-like text ({', '.join(found)})")
    return 1


if __name__ == "__main__":
    sys.exit(main())
