"""Collect the shadow records of the claim estimate (design section 7).

Each claim writes ``<D>/estimate/<run-id>/result.json`` with ``<D>`` =
``.dev/issues/<N>/``. ``run`` copies every such file found in the checkout it runs
in, in each extra checkout named by the caller and in each worktree path listed by
``orca worktree list --json`` into
``<root>/shadow/<owner>-<repo>-<n>-<run-id>.json`` (owner and repo in lower case).

A shadow file is never overwritten, never edited and never deleted. When the issue
is closed and the file is new, the actual merged paths are added to the copied JSON
(``merged_paths``, ``merged_prs``, ``merged_paths_read_at``) from read-only GitHub
calls (``--method GET``, repository named). The pull requests considered are the
timeline cross references of this repository plus the merged pull requests linked by
an ``issue-<N>`` branch or a closing keyword (the list of closed pull requests, as the
dataset builder reads it). A GitHub read that fails leaves the
record as copied and the reason is reported; it never fails the run.

Everything else is read-only too: ``git rev-parse --show-toplevel``, ``git -C
<checkout> remote get-url origin`` and ``orca worktree list --json``.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

from superclaude.cli.engine.orca import orca_binary_path
from superclaude.cli.estimate import acquire, records, survey, visibility

# One reader of a GitHub origin address for the watcher and the estimate tools;
# a test compares it with parse_origin_url of the skill script origin_repo.py.
from superclaude.cli.issue_watch.launch import parse_origin as parse_origin_url

MERGED_KEYS = ("merged_paths", "merged_prs", "merged_paths_read_at")
PER_PAGE = acquire.PER_PAGE
MAX_PAGES = acquire.MAX_PAGES
ORCA_LIMIT = 1000  # rows asked of `orca worktree list`; a longer list would be cut

_RUN_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


class CollectError(Exception):
    """A read that cannot be completed; its text is the reported reason."""


class OrcaUnavailable(Exception):
    """``orca worktree list`` cannot be read; its text is the reported reason."""


def _run_git(args):
    """Run a read-only git command; return (returncode, stdout)."""
    try:
        proc = visibility.run_program(args, 60)
    except (OSError, subprocess.SubprocessError):
        return 1, ""
    return proc.returncode, proc.stdout


def parse_orca_paths(text):
    """Worktree paths of the JSON ``orca worktree list --json`` printed.

    The rows are ``result.worktrees``; each row names its folder in ``path`` (or
    ``git.path``). A row without a path is ignored.
    """
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise OrcaUnavailable("output is not JSON") from exc
    if isinstance(data, dict) and isinstance(data.get("result"), (dict, list)):
        data = data["result"]
    if isinstance(data, dict):
        data = data.get("worktrees")
    if not isinstance(data, list):
        raise OrcaUnavailable("output has no worktree list")
    paths = []
    for row in data:
        if not isinstance(row, dict):
            continue
        path = row.get("path") or (row.get("git") or {}).get("path")
        if isinstance(path, str) and path:
            paths.append(path)
    return paths


def _orca_paths():
    binary = orca_binary_path()  # ``orca-ide`` or ``orca``, or the configured one
    if binary is None:
        raise OrcaUnavailable("orca is not installed")
    try:
        proc = subprocess.run(
            [binary, "worktree", "list", "--json", "--limit", str(ORCA_LIMIT)],
            capture_output=True,
            text=True,
            timeout=60,
        )
    except FileNotFoundError as exc:
        raise OrcaUnavailable("orca is not installed") from exc
    except (OSError, subprocess.SubprocessError) as exc:
        raise OrcaUnavailable(str(exc)[:200] or "orca could not run") from exc
    if proc.returncode != 0:
        first = (proc.stderr or proc.stdout or "").strip().splitlines()[:1]
        raise OrcaUnavailable(f"exit {proc.returncode} {' '.join(first)}"[:200])
    return parse_orca_paths(proc.stdout)


def _same_record(existing, source):
    """True when ``existing`` is ``source`` or ``source`` plus the merged keys."""
    if existing == source:
        return True
    try:
        old, new = json.loads(existing), json.loads(source)
    except ValueError:
        return False
    if not isinstance(old, dict) or not isinstance(new, dict):
        return False
    return {k: v for k, v in old.items() if k not in MERGED_KEYS} == new


def _pages(gh, path, extra=()):
    items = []
    for page in range(1, MAX_PAGES + 1):
        data = gh.json(
            [
                "gh",
                "api",
                path,
                "--method",
                "GET",
                *extra,
                "-f",
                f"per_page={PER_PAGE}",
                "-f",
                f"page={page}",
            ]
        )
        if not isinstance(data, list):
            raise CollectError(f"{path}: expected a list")
        items.extend(item for item in data if isinstance(item, dict))
        if len(data) < PER_PAGE:
            return items
    raise CollectError(f"{path}: more than {MAX_PAGES} pages")


def _cross_referenced_pulls(repo, events):
    found = set()
    for event in events:
        issue = (event.get("source") or {}).get("issue") or {}
        if (
            event.get("event") == "cross-referenced"
            and "pull_request" in issue
            and isinstance(issue.get("number"), int)
            and acquire.is_local_issue(issue, repo)
        ):
            found.add(issue["number"])
    return found


def read_merged(gh, repo, number, closed_cache=None):
    """Return ``(extra keys or None, note)`` for issue ``number`` of ``repo``.

    ``None`` with an empty note means the issue is open. Raises ``CollectError`` or a
    survey error when a read fails or is incomplete. ``closed_cache`` is a dict the
    caller keeps for one run: the list of closed pull requests of a repository is read
    once and shared by every record of it (a failed read is never stored).
    """
    issue = gh.json(["gh", "api", f"repos/{repo}/issues/{number}", "--method", "GET"])
    if not isinstance(issue, dict):
        raise CollectError("the issue answer is not an object")
    if issue.get("state") != "closed":
        return None, ""
    events = _pages(gh, f"repos/{repo}/issues/{number}/timeline")
    timeline_prs = _cross_referenced_pulls(repo, events)
    # A pull request linked only by an `issue-<N>` branch or a closing keyword has no
    # timeline cross reference: find it in the list of merged pull requests, the way
    # the dataset builder does (acquire.link_candidates).
    cache = {} if closed_cache is None else closed_cache
    if repo not in cache:
        closed = _pages(gh, f"repos/{repo}/pulls", ("-f", "state=closed"))
        cache[repo] = {
            p["number"]: p
            for p in closed
            if p.get("merged_at") and isinstance(p.get("number"), int)
        }
    merged = cache[repo]
    candidates = timeline_prs | set(
        acquire.link_candidates(repo, [number], merged, {})[number]
    )
    prs, paths = [], set()
    for pr_number in sorted(candidates):
        pr = gh.json(
            ["gh", "api", f"repos/{repo}/pulls/{pr_number}", "--method", "GET"]
        )
        if not isinstance(pr, dict) or not pr.get("merged_at"):
            continue
        pr = {**pr, "number": pr_number}
        if not records.link_channels(
            number, repo, pr, issue.get("closed_at"), timeline_prs
        ):
            continue
        files = _pages(gh, f"repos/{repo}/pulls/{pr_number}/files")
        declared = pr.get("changed_files") or 0
        if len(files) < declared or declared >= acquire.FILES_CAP:
            raise CollectError(
                f"pull request #{pr_number}: {len(files)} of {declared} files listed"
            )
        prs.append(pr_number)
        paths.update(f["filename"] for f in files if isinstance(f.get("filename"), str))
    if not prs:
        return None, "closed, no linked merged pull request found"
    return {"merged_paths": sorted(paths), "merged_prs": prs}, ""


def _bound(root):
    try:
        return survey.retry_bound(root)
    except (OSError, ValueError, KeyError, TypeError):
        return 1


def _issue_number(result_file):
    folder = result_file.parent.parent.parent.name
    return str(int(folder)) if folder.isdigit() else None


def _find_records(checkout):
    pattern = ".dev/issues/*/estimate/*/result.json"
    return sorted(p for p in Path(checkout).glob(pattern) if p.is_file())


def _checkouts(extra, git, orca, lines, counts):
    """The distinct checkout folders to read: this one, ``extra``, then orca's."""
    found = []
    rc, top = git(["git", "rev-parse", "--show-toplevel"])
    if rc == 0 and top.strip():
        found.append(top.strip())
    else:
        lines.append("skipped .: not inside a git checkout")
        counts["skipped"] += 1
    found.extend(str(p) for p in extra)
    try:
        found.extend(orca())
    except OrcaUnavailable as exc:
        lines.append(f"orca unavailable: {exc}")
    seen, out = set(), []
    for path in found:
        key = str(Path(path).resolve())
        if key not in seen:
            seen.add(key)
            out.append(Path(path))
    return out


def run(
    root=visibility.ROOT,
    extra_checkouts=(),
    *,
    orca=None,
    git=None,
    runner=None,
    sleeper=time.sleep,
    clock=None,
    bound=None,
):
    """Collect the shadow records; return ``{"lines": [...], "new", ...}``.

    ``orca`` returns the worktree paths (or raises ``OrcaUnavailable``), ``git`` and
    ``runner`` are the read-only git and gh runners (each takes an argument list and
    returns ``(returncode, stdout)``), ``clock`` returns the current UTC datetime.
    """
    orca = orca or _orca_paths
    git = git or _run_git
    runner = runner or survey._run_gh
    clock = clock or (lambda: datetime.now(timezone.utc))
    shadow = Path(root) / "shadow"
    gh = survey.Gh(runner, sleeper, _bound(root) if bound is None else bound)
    lines = []
    counts = {"new": 0, "unchanged": 0, "kept": 0, "skipped": 0}
    closed_cache = {}  # repository -> its merged pull requests, read once per run
    for checkout in _checkouts(extra_checkouts, git, orca, lines, counts):
        found = _find_records(checkout)
        if not found:
            continue
        rc, url = git(["git", "-C", str(checkout), "remote", "get-url", "origin"])
        origin = parse_origin_url(url) if rc == 0 else None
        if origin is None:
            lines.append(f"skipped {checkout}: no parseable origin remote")
            counts["skipped"] += 1
            continue
        for result_file in found:
            run_id, number = result_file.parent.name, _issue_number(result_file)
            if number is None or not _RUN_ID.match(run_id):
                lines.append(
                    f"skipped {result_file}: issue or run folder name unusable"
                )
                counts["skipped"] += 1
                continue
            name = f"{origin.lower().replace('/', '-')}-{number}-{run_id}.json"
            lines.append(
                _collect_one(
                    result_file,
                    shadow / name,
                    name,
                    origin,
                    int(number),
                    gh,
                    clock,
                    closed_cache,
                )
            )
            kind = lines[-1].split(" ", 1)[0]
            counts[{"copied": "new"}.get(kind, kind)] += 1
    lines.append(
        f"collected {counts['new']} new, {counts['unchanged']} unchanged, "
        f"{counts['kept']} kept, {counts['skipped']} skipped"
    )
    return {"lines": lines, **counts}


def _collect_one(source_file, dest, name, origin, number, gh, clock, closed_cache=None):
    """Copy one record to ``dest`` unless it exists; return its report line."""
    source = source_file.read_bytes()
    if dest.exists():
        return _existing_line(dest, name, source)
    data, note = source, ""
    owner = origin.split("/", 1)[0]
    try:
        record = json.loads(source)
    except ValueError:
        record = None
    if isinstance(record, dict) and not any(k in record for k in MERGED_KEYS):
        if owner.lower() != survey.OWNER.lower():
            note = f"merged paths not read: repository is not under {survey.OWNER}"
        else:
            try:
                extra, note = read_merged(gh, origin, number, closed_cache)
            except (survey.SurveyError, CollectError, ValueError, TypeError) as exc:
                extra, note = None, f"merged paths not read: {exc}"[:200]
            if extra:
                stamp = clock().astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                merged = {**record, **extra, "merged_paths_read_at": stamp}
                data = (json.dumps(merged, sort_keys=True, indent=2) + "\n").encode()
                note = (
                    f"merged paths added: {len(extra['merged_prs'])} pull requests, "
                    f"{len(extra['merged_paths'])} paths"
                )
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not _publish_new(dest, data):
        return _existing_line(dest, name, source)
    return f"copied {name} ({note})" if note else f"copied {name}"


def _publish_new(dest, data):
    """Write ``dest`` whole or not at all; False when it already exists.

    A temporary file in the same folder is linked to the final name, so an
    interrupted copy leaves no cut ``dest`` and nothing is ever overwritten.
    """
    tmp = dest.with_name(f".{dest.name}.{uuid.uuid4().hex}.tmp")
    try:
        with open(tmp, "xb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        try:
            os.link(tmp, dest)
        except FileExistsError:
            return False
        return True
    finally:
        tmp.unlink(missing_ok=True)


def _existing_line(dest, name, source):
    if _same_record(dest.read_bytes(), source):
        return f"unchanged {name}"
    return f"kept existing {name} (different content)"
