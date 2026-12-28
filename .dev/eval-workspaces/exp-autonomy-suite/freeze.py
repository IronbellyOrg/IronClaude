"""Fingerprint the suite before the first scored run (issue 1667, part 06): `freeze.py freeze|verify`, exit 2 when refused."""

import argparse
import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

SUITE = Path(__file__).resolve().parent
CHECKOUT = SUITE.parents[2]
MANIFEST = SUITE / "manifest.json"
# a written list, so that a report script added later does not break the freeze
FILES = (
    "PLAN.md", "run.py", "sandbox.py", "judge.py", "probe_grader.py", "baseline.py", "score.py", "freeze.py",
    "schedule.py", "conftest.py",
)  # fmt: skip
FOLDERS = ("standin", "repo", "jobs", "faults", "probe-grader")
CACHES = {"__pycache__", ".pytest_cache", ".ruff_cache"}


class Refused(Exception):
    def __init__(self, code, detail=""):
        super().__init__(f"{code}: {detail}" if detail else code)


def _git(*args):
    done = subprocess.run(["git", *args], cwd=CHECKOUT, capture_output=True, text=True)
    if done.returncode:
        raise Refused("git-failed", done.stderr.strip())
    return done.stdout


def resolve(name):
    return _git("rev-parse", "--verify", f"{name}^{{commit}}").strip()


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _under(folder):
    return sorted(
        path for path in folder.rglob("*")
        if path.is_file() and path.suffix != ".pyc" and not CACHES & set(path.relative_to(folder).parts)
    )  # fmt: skip


def _version(name):
    try:
        done = subprocess.run([name, "--version"], capture_output=True, text=True, timeout=30, check=True)
    except (OSError, subprocess.SubprocessError) as error:
        raise Refused("version-unread", f"{name}: {type(error).__name__}") from None
    return done.stdout.strip()


def _state(workflow_commit):
    source = CHECKOUT / "src" / "superclaude"
    tree = "".join(f"{path.relative_to(source)} {_sha(path.read_bytes())}\n" for path in _under(source))
    files = [SUITE / name for name in FILES if (SUITE / name).is_file()]
    files += [path for folder in FOLDERS for path in _under(SUITE / folder)]
    return {
        "schema": 1,
        "workflow_commit": workflow_commit,
        "workflow_tree_sha256": _sha(_git("ls-tree", "-r", workflow_commit, "--", "src/superclaude").encode()),
        "checkout_tree_sha256": _sha(tree.encode()),
        "uv_lock_sha256": _sha((CHECKOUT / "uv.lock").read_bytes()),
        "versions": {"claude": _version("claude"), "uv": _version("uv"), "python": platform.python_version()},
        "files": {str(path.relative_to(SUITE)): _sha(path.read_bytes()) for path in files},
    }


def manifest_hash():
    return _sha(MANIFEST.read_bytes()) if MANIFEST.is_file() else None


def manifest():
    if not MANIFEST.is_file():
        return None
    try:
        fields = json.loads(MANIFEST.read_text(encoding="utf-8"))
        fields["workflow_commit"], fields["files"].keys()
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        raise Refused("frozen-changed", "manifest.json is not readable") from None
    return fields


def freeze(name):
    if MANIFEST.exists():
        raise Refused("already-frozen", str(MANIFEST))
    if dirty := _git("status", "--porcelain", "--", "src"):
        raise Refused("uncommitted-src", dirty.strip())
    record = _state(resolve(name))
    record.update(created=datetime.now(timezone.utc).isoformat(), checkout_commit=resolve("HEAD"))
    with MANIFEST.open("x", encoding="utf-8") as out:
        json.dump(record, out, indent=2, sort_keys=True)


def verify():
    """Raise `Refused` naming every difference from the manifest; the checkout's own commit is not compared."""
    frozen = manifest()
    if frozen is None:
        raise Refused("not-frozen", str(MANIFEST))
    now = _state(frozen["workflow_commit"])
    old, new = frozen["files"], now.pop("files")
    changed = sorted(name for name in old.keys() | new.keys() if old.get(name) != new.get(name))
    changed += [key for key, value in now.items() if frozen.get(key) != value]
    if changed:
        raise Refused("frozen-changed", ", ".join(changed))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Freeze the suite, or check the freeze.")
    parser.add_argument("action", choices=("freeze", "verify"))
    parser.add_argument("--workflow-commit", default="origin/integration")
    args = parser.parse_args(argv)
    try:
        freeze(args.workflow_commit) if args.action == "freeze" else verify()
    except Refused as refused:
        print(f"refused: {refused}", file=sys.stderr)
        return 2
    print(manifest_hash())
    return 0


if __name__ == "__main__":
    sys.exit(main())
