"""Visibility gate and output router for the estimation evidence tools.

The gate asks GitHub (read only) whether a repository is public. Anything
other than a clear "public, not archived" answer counts as non_public, so a
failure never leaks private data into a committed path.

The router decides where a per-record file may be written:

- public repository: ``.dev/estimation/dataset/pending/`` (committed) or
  anywhere under ``.dev/estimation/local/``;
- non-public repository: anywhere under ``.dev/estimation/local/`` only.

Anything else raises ``RouteError``. ``finalize`` moves the pending folders
into folders named by the snapshot identifier.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(".dev/estimation")
PUBLIC = "public"
NON_PUBLIC = "non_public"
# The one row a committed file holds for all non-public repositories together: counts
# only, no name. The project's repository is public, so a committed file never names one.
NON_PUBLIC_AGGREGATE = "(non-public repositories, aggregate)"
_SNAPSHOT_ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")


class RouteError(Exception):
    """A write or finalize that the router refuses."""


def _run_gh(args):
    """Run a gh command; return (returncode, stdout). Never raises on failure."""
    try:
        proc = subprocess.run(args, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return 1, ""
    return proc.returncode, proc.stdout


def classify(owner_repo, runner=_run_gh):
    """Return ``public`` only for a public, non-archived repository."""
    owner, _, repo = owner_repo.partition("/")
    if not owner or not repo or "/" in repo:
        return NON_PUBLIC
    try:
        rc, out = runner(["gh", "api", f"repos/{owner}/{repo}", "--method", "GET"])
        data = json.loads(out)
    except (ValueError, OSError, TypeError):
        return NON_PUBLIC
    if rc != 0 or not isinstance(data, dict):
        return NON_PUBLIC
    if data.get("visibility") == "public" and data.get("archived") is False:
        return PUBLIC
    return NON_PUBLIC


def pending_root(visibility, root=ROOT):
    root = Path(root)
    if visibility == PUBLIC:
        return root / "dataset" / "pending"
    return root / "local" / "pending"


def _inside(path, folder):
    path, folder = Path(path).resolve(), Path(folder).resolve()
    return path == folder or folder in path.parents


def check_write(visibility, path, root=ROOT):
    """Raise RouteError unless a per-record file may be written at ``path``."""
    root = Path(root)
    in_local = _inside(path, root / "local")
    if visibility == PUBLIC:
        if in_local or _inside(path, pending_root(PUBLIC, root)):
            return Path(path)
        raise RouteError(
            f"public per-record write outside dataset/pending/ and local/: {path}"
        )
    if in_local:
        return Path(path)
    raise RouteError(f"non-public per-record write outside local/: {path}")


def write_record(visibility, path, text, root=ROOT):
    """Write one per-record file after the router has checked the path."""
    target = check_write(visibility, path, root)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target


def write_aggregate_counts(owner_repo, counts, root=ROOT):
    """Write the committed counts-only file of a non-public repository.

    Every value must be a plain integer, so no per-record data can ride along.
    """
    if not counts or any(
        not isinstance(k, str) or isinstance(v, bool) or not isinstance(v, int)
        for k, v in counts.items()
    ):
        raise RouteError("aggregate counts must be a non-empty mapping of str to int")
    name = owner_repo.replace("/", "__")
    target = Path(root) / "dataset" / "pending" / "aggregate" / f"{name}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    body = json.dumps(
        {"repository": owner_repo, "counts": dict(sorted(counts.items()))}, indent=2
    )
    target.write_text(body + "\n", encoding="utf-8")
    return target


def finalize(snapshot_id, root=ROOT):
    """Move both pending roots into folders named ``snapshot_id``.

    Refuses to overwrite an existing identifier folder (on either side) and
    checks both sides before moving anything.
    """
    if not _SNAPSHOT_ID.match(snapshot_id or ""):
        raise RouteError(f"invalid snapshot id: {snapshot_id!r}")
    root = Path(root)
    pairs = [
        (root / "dataset" / "pending", root / "dataset" / snapshot_id),
        (root / "local" / "pending", root / "local" / snapshot_id),
    ]
    for _, dst in pairs:
        if dst.exists():
            raise RouteError(f"snapshot folder already exists: {dst}")
    moved = [(src, dst) for src, dst in pairs if src.exists()]
    if not moved:
        raise RouteError("nothing to finalize: no pending folder exists")
    for src, dst in moved:
        shutil.move(str(src), str(dst))
    return [dst for _, dst in moved]
