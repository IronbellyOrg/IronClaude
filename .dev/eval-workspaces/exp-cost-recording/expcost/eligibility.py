"""Walk finished packages newest first and copy the first 12 eligible ones (issue 1666, part 02).

`python -m expcost.eligibility <tasks done folder> <projects folder> <private folder> [--leave-out <package>]
[--leave-out-id <session id>]`. It never compares a session's token sums with its running total. It prints and
stores package names, session ids, file hashes and reason words only.
"""

import argparse
import hashlib
import json
import shutil
import sys
import time
from pathlib import Path

from expcost import explore, realcheck, record, sessions

WANTED = 12
RECENT_SECONDS = 3600
_ROW_ERRORS = (
    (sessions.MissingHelper, "missing-helper"),
    (record.UnmatchedRecord, "unmatched-record"),
    (record.OpenTask, "open-task"),
    (record.OverlappingTasks, "overlapping-tasks"),
    (sessions.UsageError, "count-error"),
)


class Refused(Exception):
    """The walk does not start."""


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _files(session):
    """A session file and every helper file under its `subagents` folder."""
    return [session, *sorted((session.with_suffix("") / "subagents").rglob("*.jsonl"))]


def _stale(session, last_total_line):
    """A main-file reply after the last running total, or a helper reply later than the last main reply."""
    sessions.replies(session)  # checks the shape of every reply line before the fields are read below
    last_stamp = ""
    for number, line in sessions.records(session):
        if line["type"] != "assistant" or (line.get("message") or {}).get("model") == sessions.SYNTHETIC:
            continue
        if number > last_total_line:
            return True
        last_stamp = max(last_stamp, line.get("timestamp") or "")
    return any(
        reply["last_ts"] > last_stamp
        for path in sessions.helper_files(session).values()
        for reply in sessions.replies(path)
    )


def _fault(package, selected):
    """The reason word a package is rejected for after its sessions are known, or None."""
    try:
        for session in selected:
            totals = sessions.running_totals(session)
            counts = (n for total in totals for by_kind in total["by_model"].values() for n in by_kind.values())
            if any(type(n) is not int or n < 0 for n in counts):
                return "total-count"
            if not totals:
                return "no-total"
            if explore._falls(totals):
                return "falling-total"
            if _stale(session, totals[-1]["line"]):
                return "stale-total"
        record.rows(package, selected)
    except tuple(kind for kind, _ in _ROW_ERRORS) as error:
        return next(word for kind, word in _ROW_ERRORS if isinstance(error, kind))
    return None


def _judge(package, found, leave_out_ids, now):
    """(reason word or None, the package's sessions)."""
    if not (package / "progress.md").is_file():
        return "no-record", []
    try:
        selected = [session for session in found if realcheck._writes_record(session, package.name)]
    except (sessions.UsageError, OSError):
        return "unreadable", []
    if not selected:
        return "no-session", []
    try:
        if any(now - path.stat().st_mtime < RECENT_SECONDS for session in selected for path in _files(session)):
            return "recent", selected
        if any(session.stem in leave_out_ids for session in selected):
            return "left-out-session", selected
        return _fault(package, selected), selected
    except (OSError, UnicodeDecodeError):  # a helper file or a task record that cannot be opened or decoded
        return "unreadable", selected


def _copy(selected, target):
    """Copy the sessions under `target`, keeping the layout; returns the copied session paths."""
    copies = []
    for session in selected:
        folder = target / session.parent.name
        folder.mkdir(parents=True, exist_ok=True)
        copies.append(Path(shutil.copy2(session, folder / session.name)))
        helpers = session.with_suffix("") / "subagents"
        if helpers.is_dir():
            shutil.copytree(helpers, folder / session.stem / "subagents")
    return copies


def walk(done_folder, projects_folder, private, leave_out_names=(), leave_out_ids=(), folder_name="IronClaude"):
    private = Path(private)
    if private.exists() and any(private.iterdir()):
        raise Refused(f"the private folder is not empty: {private}")
    private.mkdir(parents=True, exist_ok=True)
    private.chmod(0o700)
    every = realcheck.packages(done_folder)
    chosen = [path for path in every if path.name not in leave_out_names]
    found = realcheck.candidates(projects_folder, [path.name for path in chosen], folder_name)
    ids = {
        path.stem
        for folder in Path(projects_folder).iterdir() if folder.is_dir() and folder_name in folder.name
        for path in folder.glob("*.jsonl")
    }
    accepted, rejected, now = [], [], time.time()
    copies = private / "copies"
    for package in chosen:
        reason, selected = _judge(package, found[package.name], leave_out_ids, now)
        if reason is None:
            target = copies / package.name
            copied = _copy(selected, target)
            # The same checks on what was copied: a source that changed in between cannot slip in.
            reason = _fault(package, copied)
            if reason is not None:
                shutil.rmtree(target)
        if reason is not None:
            rejected.append({"package": package.name, "reason": reason})
            continue
        accepted.append({
            "package": package.name,
            "sessions": [{"project": path.parent.name, "id": path.stem} for path in copied],
            "files": {
                str(path.relative_to(copies)): sha256(path) for path in sorted(target.rglob("*")) if path.is_file()
            },
        })
        if len(accepted) == WANTED:
            break
    if len(accepted) < WANTED and copies.exists():
        shutil.rmtree(copies)
    names = {path.name for path in every}
    result = {
        "folder_filter": folder_name,
        "count": len(accepted),
        "accepted": accepted,
        "rejected": rejected,
        "left_out_packages": {name: name in names for name in leave_out_names},
        "left_out_ids": {ident: ident in ids for ident in leave_out_ids},
    }
    (private / "walk.json").write_text(json.dumps(result, indent=1, sort_keys=True) + "\n")
    return result


def main(argv):
    parser = argparse.ArgumentParser(prog="expcost.eligibility")
    parser.add_argument("done_folder")
    parser.add_argument("projects_folder")
    parser.add_argument("private")
    parser.add_argument("--leave-out", action="append", default=[])
    parser.add_argument("--leave-out-id", action="append", default=[])
    parser.add_argument("--name", default="IronClaude", help="what the name of a projects folder of this repository holds")
    args = parser.parse_args(argv)
    result = walk(args.done_folder, args.projects_folder, args.private, args.leave_out, args.leave_out_id, args.name)
    for row in result["accepted"]:
        print("accepted", row["package"], " ".join(session["id"] for session in row["sessions"]))
    for row in result["rejected"]:
        print("rejected", row["package"], row["reason"])
    print(f"count={result['count']} filter={args.name} left_out_ids={json.dumps(result['left_out_ids'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
