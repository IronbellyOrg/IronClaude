"""Record and check sha256 of named files: manifest.py write <file>... | check."""

import hashlib
import json
import sys
from pathlib import Path

NAME = "freeze.json"


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv: list[str], root: Path | None = None) -> int:
    root = root or Path(__file__).parent
    record = root / NAME
    if len(argv) > 1 and argv[0] == "write":
        base = root.resolve()  # resolve() follows "..", and symlinks
        outside = [
            n
            for n in argv[1:]
            if Path(n).is_absolute() or not (root / n).resolve().is_relative_to(base)
        ]
        if outside:
            print("not a relative path inside this folder: " + ", ".join(outside))
            return 1
        missing = [n for n in argv[1:] if not (root / n).is_file()]
        if missing:
            print("missing: " + ", ".join(missing))
            return 1
        files = {n: _digest(root / n) for n in argv[1:]}
        record.write_text(json.dumps({"files": files}, indent=2) + "\n", "utf-8")
        return 0
    if argv == ["check"]:
        try:
            files = dict(json.loads(record.read_text("utf-8"))["files"])
        except (OSError, ValueError, KeyError, TypeError):
            print(f"{NAME}: missing or unreadable")
            return 1
        if not files:
            print(f"{NAME}: lists no file")
            return 1
        bad = [
            n
            for n, want in files.items()
            if not (root / n).is_file() or _digest(root / n) != want
        ]
        for name in bad:
            print(f"changed or missing: {name}")
        return 1 if bad else 0
    print("usage: manifest.py write <file>... | check")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
