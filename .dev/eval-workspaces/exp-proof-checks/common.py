"""Common code of the four proof checks (issue 1672, part 01). No model and no network.

A check that imports a file from `src/`, `superclaude.cli.review.decide.eval.runner_env`
included (this module uses it), lists that file under `frozen_extra` in its rule file.
"""

from __future__ import annotations

import contextlib
import json
import os
import shutil
import subprocess
import tempfile
from collections.abc import Iterator
from pathlib import Path

from superclaude.cli.review.decide.eval.runner_env import (
    seeded,
    sha256_file,
    write_json_atomic,
)

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
SHARED_FILES = (
    "proof.py", "common.py", "testdiff.py", "readers.py", "score.py", "items.py", "live.py",
    "prompts/reader.md", "rules/shared.json",
)
TOOLS = ("python", "pytest", "bash", "jq", "awk", "git", "uv", "claude")
TOOL_TIMEOUT = 10.0


def tool_version(name: str) -> str:
    """The first line of `<name> --version`, or `absent`, or `timeout`."""
    program = shutil.which(name)
    if program is None:
        return "absent"
    try:
        done = subprocess.run([program, "--version"], capture_output=True, text=True, timeout=TOOL_TIMEOUT)
    except subprocess.TimeoutExpired:
        return "timeout"
    lines = (done.stdout or done.stderr).splitlines()
    return lines[0] if lines else ""


def _frozen_files(check: str, root: Path, repo: Path) -> dict[str, Path]:
    """Every deciding file of a check by name. A missing one, or no check code, is an error."""
    folder = root / check
    own = [p for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts]
    if not own:
        raise ValueError(f"no file in the check folder {check}")
    rule = root / "rules" / f"{check}.json"
    files = {name: root / name for name in (*SHARED_FILES, f"rules/{check}.json")}
    files.update({p.relative_to(root).as_posix(): p for p in own})
    if rule.is_file():
        extras = json.loads(rule.read_text(encoding="utf-8")).get("frozen_extra", [])
        files.update({name: repo / name for name in extras})
    missing = sorted(name for name, path in files.items() if not path.is_file())
    if missing:
        raise ValueError(f"missing file: {', '.join(missing)}")
    return files


def freeze(check: str, round_: int, root: Path = ROOT, repo: Path = REPO) -> Path:
    """Write the fingerprints of every deciding file once per check and round."""
    target = root / "frozen" / f"{check}-{round_}.json"
    if target.exists():
        raise ValueError(f"already frozen: {target.name}")
    files = _frozen_files(check, root, repo)
    write_json_atomic(target, {
        "check": check,
        "round": round_,
        "extras": sorted(name for name, path in files.items() if path == repo / name != root / name),
        "files": {name: sha256_file(path) for name, path in files.items()},
        "versions": {name: tool_version(name) for name in TOOLS},
    })
    return target


def verify(check: str, round_: int, root: Path = ROOT, repo: Path = REPO) -> None:
    """Raise, naming the files, when anything frozen is changed, missing or new."""
    target = root / "frozen" / f"{check}-{round_}.json"
    if not target.is_file():
        raise ValueError(f"no freeze file {target.name}")
    frozen = json.loads(target.read_text(encoding="utf-8"))
    old = frozen["files"]
    paths = {name: (repo if name in frozen["extras"] else root) / name for name in old}
    # Recorded files first: a broken rule file must be named before anything reads it.
    changed = sorted(n for n, p in paths.items() if not p.is_file() or sha256_file(p) != old[n])
    changed = changed or sorted(_frozen_files(check, root, repo).keys() - old.keys())
    if changed:
        raise ValueError(f"changed since the freeze: {', '.join(changed)}")


@contextlib.contextmanager
def box() -> Iterator[Path]:
    """A temporary folder with its own empty `HOME`, removed on exit."""
    with tempfile.TemporaryDirectory(prefix="proof-") as folder:
        (Path(folder) / "HOME").mkdir()
        yield Path(folder)


def git_env() -> dict[str, str]:
    """The environment without `GIT_*`, so an inherited `GIT_DIR` cannot redirect a call."""
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def git_show(commit: str, path: str, repo: Path = REPO) -> bytes:
    """The bytes of the file `path` at `commit`; a folder or a missing file is an error."""
    if not commit or commit.startswith("-") or path.startswith("-"):
        raise ValueError(f"refused commit or path: {commit!r} {path!r}")
    done = subprocess.run(
        ["git", "-C", str(repo), "cat-file", "blob", f"{commit}:{path}"], capture_output=True, env=git_env()
    )
    if done.returncode:
        raise ValueError(f"no file {path} at {commit}")
    return done.stdout

SHARED_KEYS = (
    "base_commit", "seed", "problems_min", "false_alarm_max_percent", "unread_max_percent",
    "left_out_max_percent", "readers.first", "readers.second", "readers.third", "readers.stand_in",
    "readers.flags_per_packet", "readers.controls_per_packet", "readers.calls_max", "readers.usd_max",
)


ROW_KEYS = {"check", "case", "role", "state", "reason", "outcome", "flags", "seconds", "freeze"}
FLAG_KEYS = {"id", "kind", "where", "evidence"}


def write_row(path: Path, row: dict) -> None:
    """Append one result row. A bad row, or a second `ok` row for a case and freeze, is refused."""
    if set(row) != ROW_KEYS:
        raise ValueError(f"row fields differ: {sorted(set(row) ^ ROW_KEYS)}")
    if row["role"] not in ("scored", "pilot", "control") or row["state"] not in ("ok", "left_out", "broken"):
        raise ValueError(f"unknown role or state: {row['role']}, {row['state']}")
    if any(not FLAG_KEYS <= set(flag) for flag in row["flags"]):
        raise ValueError(f"a flag needs {sorted(FLAG_KEYS)}")
    path = Path(path)
    if row["state"] == "ok" and path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            old = json.loads(line)
            if (old["case"], old["freeze"], old["state"]) == (row["case"], row["freeze"], "ok"):
                raise ValueError(f"case {row['case']} already has an ok row")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, sort_keys=True) + "\n")


def load_rule(path: Path, required: tuple[str, ...] = SHARED_KEYS) -> dict:
    """Read a rule file; every dotted name in `required` must be there. No defaults."""
    rule = json.loads(Path(path).read_text(encoding="utf-8"))
    for name in required:
        node = rule
        for part in name.split("."):
            if not isinstance(node, dict) or node.get(part) is None:
                raise ValueError(f"{path}: missing value {name}")
            node = node[part]
    return rule


def draw(check: str, ids: list[str], rule: dict) -> dict:
    """Scored, pilot and reserve cases in the fixed seeded order; no person picks a case."""
    if not ids or "scored" not in rule or "pilot" not in rule:
        raise ValueError("draw needs case ids and the rule values scored and pilot")
    order = seeded(f"1672-{check}", ids)
    cut, end = rule["scored"], rule["scored"] + rule["pilot"]
    return {"scored": order[:cut], "pilot": order[cut:end], "reserve": order[end:]}
