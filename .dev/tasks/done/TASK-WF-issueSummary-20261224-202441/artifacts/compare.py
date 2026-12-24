"""Old and new comment scanner over the saved issues of issue 1741.

Run from the repository root:

    uv run --no-project python <package>/artifacts/compare.py

Writes counts only to t3-compare.log beside this file. Issue numbers go to the screen
only; issue text and values are never printed or written.
"""

import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = "f8f076baa31e8f43895010d2448eefe0220ad5f2"
SCRIPTS = Path("src/superclaude/skills/sc-issue-protocol/scripts")
SAVED = Path(".dev/issues/1741/candidates.json")


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def main() -> int:
    if not SAVED.is_file():
        print(f"the saved list {SAVED} is missing: the comparison could not run")
        return 1
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(SCRIPTS.resolve()))
    new = load("comment_scan", SCRIPTS / "comment_scan.py")
    index_line = load("fetch_candidates", SCRIPTS / "fetch_candidates.py").index_line
    with tempfile.TemporaryDirectory() as tmp:
        source = subprocess.run(
            ["git", "show", f"{BASE}:{SCRIPTS / 'comment_scan.py'}"],
            check=True,
            capture_output=True,
        ).stdout
        (Path(tmp) / "comment_scan.py").write_bytes(source)
        old = load("comment_scan_old", Path(tmp) / "comment_scan.py")

    records = json.loads(SAVED.read_text(encoding="utf-8"))
    whole = [(r["number"], r["title"] + "\n" + (r["body"] or "")) for r in records]
    views = {
        "issues (title and body)": whole,
        "single lines": [(n, line) for n, text in whole for line in text.splitlines()],
        "index lines": [(r["number"], index_line(r)) for r in records],
    }
    out = [f"old scanner: commit {BASE}; new scanner: working tree; counts only"]
    for view, texts in views.items():
        held_old = [bool(old.kinds_found(text)) for _, text in texts]
        held_new = [bool(new.kinds_found(text)) for _, text in texts]
        added = [new._added_assignment(text) for _, text in texts]
        newly = [n for (n, _), a, b in zip(texts, held_old, held_new) if b and not a]
        lost = sum(a and not b for a, b in zip(held_old, held_new))
        # New places: blank what the old assignment pattern matched, in a held text
        # too, and ask the added check about what is left.
        matched = old._COMPILED["assignment"]
        fresh = [
            n
            for n, text in texts
            if new._added_assignment(matched.sub(lambda m: " " * len(m[0]), text))
        ]
        # A verdict is a person's reading: none is needed when nothing is new.
        verdicts = (
            f"unjudged={len(newly) + len(fresh)}"
            if newly or fresh
            else "verdicts_real=0 verdicts_false_alarm=0"
        )
        out += [
            f"{view}: texts={len(texts)} held_old={sum(held_old)} "
            f"held_new={sum(held_new)} newly_held={len(newly)} no_longer_held={lost} "
            f"added_check_flags={sum(added)} "
            f"texts_with_a_new_place={len(fresh)} {verdicts}"
        ]
        if newly or fresh:
            print(f"{view}: read issues {sorted(set(newly + fresh))}")
    log = Path(__file__).with_name("t3-compare.log")
    log.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
