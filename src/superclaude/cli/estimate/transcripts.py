"""Read session transcripts for timestamps only and turn them into per-issue intervals.

Run from the repository root: ``uv run python .dev/estimation/tools/transcripts.py``.

Privacy: a transcript line is parsed, but only its ``timestamp``, ``sessionId``, ``cwd``, ``gitBranch`` and ``type``
values are ever kept. No message text is stored or written. Output goes under ``.dev/estimation/local/`` only,
because transcripts are private to this host.

Events: the intervals run between consecutive *conversation* events, lines of type ``user`` or ``assistant``. Other
line types (system turn markers, attachments, queue records, mode records) are bookkeeping written around the
conversation; counting them would put a ``system`` line between almost every assistant line and the user line that
answers it and hide every human reply wait (long gaps in the data: 1339 ``system``-to-``user`` and 229
``assistant``-to-``user`` out of 4421 over 15 minutes).

Attribution: a line belongs to issue N of repository R when a component of its ``cwd`` equals ``issue-<N>`` or
starts with ``issue-<N>-`` (R is the component before it), else when its ``gitBranch`` ends in ``issue-<N>`` or
contains ``issue-<N>-`` (R comes from the transcript folder name). A line without ``cwd`` and ``gitBranch`` keeps the
attribution of the line before it. The repository name must match exactly one in-scope repository; zero or two
matches are recorded as ``ambiguous`` and not attributed. An interval is kept only when both of its ends carry the
same attribution.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from superclaude.cli.estimate import adapters, build_dataset, visibility
from superclaude.cli.estimate.survey import scope_of

CONVERSATION_TYPES = ("user", "assistant")
_CWD_ISSUE = re.compile(r"^issue-(\d+)(?:-.*)?$")
_BRANCH_ISSUE = re.compile(r"(?:^|[/_-])issue-(\d+)(?:-|$)")
PROJECTS = Path.home() / ".claude" / "projects"


def match_repo(name, repos):
    """The full ``owner/repo`` whose repository part equals ``name`` exactly, or None for zero or several."""
    hits = sorted({r for r in repos if r.split("/", 1)[1] == name})
    return hits[0] if len(hits) == 1 else None


def repo_from_folder(folder_name, repos):
    """Repository named in a transcript folder (the project path with '/' turned into '-'), or None."""
    names = sorted({r.split("/", 1)[1] for r in repos})
    found = {n for n in names if re.search(rf"-{re.escape(n)}(?:-|$)", folder_name)}
    return match_repo(next(iter(found)), repos) if len(found) == 1 else None


def attribute(cwd, branch, folder_name, repos):
    """Return (issue_key or None, ambiguous repository name or None) for one line's cwd and branch."""
    number = repo_name = None
    if cwd:
        parts = [p for p in cwd.split("/") if p]
        for i, part in enumerate(parts):
            m = _CWD_ISSUE.match(part)
            if m:
                number, repo_name = int(m.group(1)), (parts[i - 1] if i > 0 else None)
                break
    if number is None and branch:
        m = _BRANCH_ISSUE.search(branch)
        if m:
            number = int(m.group(1))
    if number is None:
        return None, None
    repo = match_repo(repo_name, repos) if repo_name else None
    if repo is None and repo_name is None:
        repo = repo_from_folder(folder_name, repos)
    if repo is None:
        return None, repo_name or folder_name
    return f"{repo}#{number}".lower(), None


def read_events(path):
    """Yield (timestamp, session_id, cwd, branch, type) for each line that has a timestamp; nothing else is kept."""
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if '"timestamp"' not in line:
                continue
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict) or not isinstance(row.get("timestamp"), str):
                continue
            yield (
                row["timestamp"],
                row.get("sessionId"),
                row.get("cwd"),
                row.get("gitBranch"),
                row.get("type"),
            )


def transcript_files(projects):
    """(path, agent_kind, folder name) for each main and each subagent transcript.

    Names that start with a dot are skipped, as a shell glob does: macOS AppleDouble files (``._x.jsonl``) are
    not transcripts and must not be counted.
    """
    projects = Path(projects)
    for p in sorted(projects.glob("*/*.jsonl")):
        if not p.name.startswith("."):
            yield p, "main", p.parent.name
    for p in sorted(projects.glob("*/*/subagents/*.jsonl")):
        if not p.name.startswith("."):
            yield p, "subagent", p.parent.parent.parent.name


def scan(projects, repos):
    """Return (intervals, coverage) for every transcript under ``projects``."""
    intervals, ambiguous = [], set()
    oldest, files, sub_files = None, 0, 0
    sessions = {}  # issue_key -> set of session ids
    for path, kind, folder in transcript_files(projects):
        files += 1
        sub_files += kind == "subagent"
        cur_cwd = cur_branch = None
        prev = None  # (timestamp, session, type, issue_key)
        for ts, session, cwd, branch, typ in read_events(path):
            if oldest is None or adapters.seconds(ts) < adapters.seconds(oldest):
                oldest = ts
            if cwd or branch:
                cur_cwd, cur_branch = cwd or cur_cwd, branch or cur_branch
            if typ not in CONVERSATION_TYPES:
                continue
            key, amb = attribute(cur_cwd, cur_branch, folder, repos)
            if amb:
                ambiguous.add(amb)
            if (
                prev is not None
                and key is not None
                and prev[3] == key
                and adapters.seconds(ts) > adapters.seconds(prev[0])
            ):
                intervals.append(
                    adapters.make_interval(
                        "transcript",
                        key,
                        prev[0],
                        ts,
                        session,
                        kind,
                        prev[2],
                        typ,
                        prev[1],
                        session,
                    )
                )
            if key is not None:
                sessions.setdefault(key, set()).add(session)
            prev = (ts, session, typ, key)
    per_repo = {}
    for key, ids in sessions.items():
        repo = key.split("#")[0]
        per_repo[repo] = per_repo.get(repo, 0) + len(ids)
    coverage = {
        "oldest_transcript_timestamp": oldest,
        "transcript_files": files - sub_files,
        "subagent_files": sub_files,
        "issues_with_attributed_sessions": len(sessions),
        "attributed_sessions_per_repository": dict(sorted(per_repo.items())),
        "ambiguous_repository_names": sorted(ambiguous),
        "intervals": len(intervals),
    }
    return intervals, coverage


def adapter(context):
    """Registry entry: ``context`` carries ``projects`` and ``repos``."""
    return scan(context["projects"], context["repos"])[0]


adapters.register("transcript", adapter)


def scan_and_write(root, projects, repos):
    """Scan ``projects`` for ``repos``, sort the intervals and write the interval and coverage files into the
    non-public pending folder of ``root``; return the coverage dict."""
    root = Path(root)
    intervals, coverage = scan(projects, repos)
    intervals.sort(
        key=lambda i: (
            i["issue_key"],
            adapters.seconds(i["start"]),
            adapters.seconds(i["end"]),
            str(i["session_id"]),
            i["agent_kind"],
        )
    )
    pending = visibility.pending_root(visibility.NON_PUBLIC, root)
    visibility.write_record(
        visibility.NON_PUBLIC,
        pending / "transcript-intervals.jsonl",
        build_dataset.jsonl(intervals, adapters.FIELDS),
        root,
    )
    visibility.write_record(
        visibility.NON_PUBLIC,
        pending / "transcript-coverage.json",
        json.dumps(coverage, indent=2, sort_keys=True) + "\n",
        root,
    )
    return coverage


def run(root=visibility.ROOT, projects=PROJECTS, survey_path=None):
    """Scan the transcripts for the in-scope repositories and write the interval and coverage files."""
    root = Path(root)
    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
    survey = json.loads(survey_path.read_text(encoding="utf-8"))
    # the public survey names public repositories; the non-public ones are in the local file
    repos, _ = scope_of(survey, root / "local" / "pending" / "survey-local.json")
    return scan_and_write(root, projects, repos)


if __name__ == "__main__":
    from superclaude.cli.dev_submodule import guard

    with guard():
        for key, value in run().items():
            print(f"{key}: {value}")
