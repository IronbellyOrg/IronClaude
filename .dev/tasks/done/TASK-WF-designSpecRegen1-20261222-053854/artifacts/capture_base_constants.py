"""Throwaway: rebuild the fixtures of the verify-citations and manifest tests on the untouched tree and print the base constants.

Run with: uv run python .dev/tasks/to-do/<pkg>/artifacts/capture_base_constants.py
Nothing here is shipped in a source or test file.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

from click.testing import CliRunner

REPO = Path(__file__).resolve().parents[5]


def _load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, REPO / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


vc = _load("t_vc", "tests/review/test_review_verify_citations.py")
mt = _load("t_mf", "tests/review/test_review_manifest.py")


def build_repo(tmp_path: Path):
    """The `repo` fixture of test_review_verify_citations.py, copied step for step."""
    root = tmp_path / "repo"
    (root / "src").mkdir(parents=True)
    (root / "src/a.py").write_text(
        "alpha beta gamma delta\nsecond line here\nthird line\n"
    )
    outside = tmp_path / "secret.txt"
    outside.write_text("x\n")
    (root / "src/link.txt").symlink_to(outside)
    cards = tmp_path / "cards"
    cards.mkdir()
    (cards / "r1.md").write_text(
        vc._card(
            vc._line("OK", "src/a.py", 1, 2, "alpha beta gamma delta"),
            vc._line("NOFILE", "src/nope.py", 1, 1),
            vc._line("RANGE", "src/a.py", 2, 9),
            vc._line("QUOTE", "src/a.py", 1, 1, "words that are not in the file"),
            vc._line("OUTSIDE", "src/link.txt", 1, 1),
        )
    )
    (cards / "r2.md").write_text(vc._card(vc._line("UNLISTED", "src/other.py", 1, 1)))
    snap = tmp_path / "input-snapshot.yaml"
    snap.write_text(
        "file_list:\n  - path: src/a.py\n  - path: src/nope.py\n  - path: src/link.txt\n"
    )
    return tmp_path, root


def show(label: str, tmp: Path, res, out: str) -> None:
    assert res.exit_code == 0, res.output
    pre = (tmp / out / "panel/precheck.json").read_bytes()
    console = res.output.replace(str(tmp / out), "<OUT>")
    print(f"{label} precheck_sha256={hashlib.sha256(pre).hexdigest()}")
    print(f"{label} console={console.rstrip()}")


def main() -> None:
    with tempfile.TemporaryDirectory() as d:
        tmp, root = build_repo(Path(d))
        show("default(out)", tmp, vc._run(tmp, root), "out")
        row = json.loads(vc._line("COV", "src/nope.py", 1, 1))
        row["coverage_rows"] = ["R-1"]
        (tmp / "cards/r3.md").write_text(vc._card(json.dumps(row)))
        cover = tmp / "coverage.json"
        cover.write_text(
            json.dumps(
                {"r1": {}, "r2": {}, "r3": {"assigned": ["R-1"], "observed": ["R-1"]}}
            )
        )
        show("coverage(out2)", tmp, vc._run(tmp, root, "--coverage", str(cover), out="out2"), "out2")
    print(f"manifest sha256_json(fresh())={mt.mf.sha256_json(mt.fresh())}")


if __name__ == "__main__":
    main()
