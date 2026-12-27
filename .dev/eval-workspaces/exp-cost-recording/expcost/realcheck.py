"""Read real finished packages with `rows` and print counts only. Start state: none; it reads no runtime id at start.

Usage: python -m expcost.realcheck <tasks done folder> <projects folder> [--max 10] [--name IronClaude]
       [--limit-seconds 1800]

Exit code: 0 a package gave rows, 1 none did, 3 the check stopped at `--limit-seconds` (it then prints one line
`stopped: limit-seconds=<value> reached before the check ended`; 0 switches the limit off).
"""

import argparse
import re
import signal
import sys
from collections import Counter
from pathlib import Path

from expcost import record, sessions

STAMP = re.compile(r"(\d{8}-\d{6})$")
ROW_KINDS = ("task", "round", "review", "outside", "other", "totals_check", "client_starts")
LIMIT_EXIT = 3  # the check stopped at its time limit; 0 is a good row, 1 is none, 2 is a wrong command line


class _LimitReached(Exception):
    pass


def packages(done_folder):
    """The package folders whose name ends with a timestamp, newest first by that timestamp."""
    found = [path for path in Path(done_folder).iterdir() if path.is_dir() and STAMP.search(path.name)]
    return sorted(found, key=lambda path: STAMP.search(path.name).group(1), reverse=True)


def candidates(projects_folder, names, folder_name):
    """Package name to the session files, in the projects folders of this repository, in which that name occurs.

    The name counts when it is in the session file or in one of its helper files; the session file is listed once.
    """
    found = {name: [] for name in names}
    folders = [path for path in sorted(Path(projects_folder).iterdir()) if path.is_dir() and folder_name in path.name]
    for folder in folders:
        for session in sorted(folder.glob("*.jsonl")):
            try:
                texts = [path.read_bytes() for path in (session, *sessions.helper_files(session).values())]
            except OSError:
                # An unreadable file may write any record: list it under every name, so the caller meets the error.
                for name in names:
                    found[name].append(session)
                continue
            for name in names:
                if any(name.encode() in data for data in texts):
                    found[name].append(session)
    return found


def _writes_record(session, package_name):
    """Whether a session or one of its helper files holds a call that writes this package's task record."""
    for path in (session, *sessions.helper_files(session).values()):
        for call in sessions.tool_calls(path):
            if call["record_path"] and call["record_path"].endswith("/" + package_name + "/progress.md"):
                return True
    return False


def _totals(rows):
    return ",".join(str(sum(row[name] for row in rows)) for name in sessions.TOKEN_NAMES)


def _error(error):
    """The name of an error with its task id and kind, never its text."""
    parts = [type(error).__name__]
    if isinstance(error, record.UnmatchedRecord):
        parts += [f"task={error.task_id}", f"kind={error.kind}"]
    elif isinstance(error, record.OpenTask):
        parts.append(f"task={error.task_id}")
    elif isinstance(error, record.OverlappingTasks):
        parts.append("tasks=" + ",".join(error.task_ids))
    return " ".join(parts)


def _stop(signum, frame):
    raise _LimitReached


def main(argv):
    parser = argparse.ArgumentParser(prog="expcost.realcheck")
    parser.add_argument("done_folder")
    parser.add_argument("projects_folder")
    parser.add_argument("--max", type=int, default=10)
    parser.add_argument("--name", default="IronClaude", help="what the name of a projects folder of this repository holds")
    parser.add_argument("--limit-seconds", type=float, default=1800, help="stop after this many seconds; 0 is no limit")
    args = parser.parse_args(argv)

    # shortcut: the timer needs the main thread of a system with SIGALRM, and it stops the check between two Python
    # steps, so one long read can pass the limit; upgrade when the check must run elsewhere.
    before = signal.signal(signal.SIGALRM, _stop)
    signal.setitimer(signal.ITIMER_REAL, max(args.limit_seconds, 0))
    try:
        return _check(args)
    except _LimitReached:
        print(f"stopped: limit-seconds={args.limit_seconds:g} reached before the check ended")
        return LIMIT_EXIT
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, before)


def _check(args):
    chosen = packages(args.done_folder)[:args.max]
    found = candidates(args.projects_folder, [path.name for path in chosen], args.name)
    tried = ok = no_session = left_out = read_errors = 0
    rejected = Counter()
    for package in chosen:
        tried += 1
        selected = []
        for session in found[package.name]:
            try:
                writes = _writes_record(session, package.name)
            except sessions.UsageError as error:
                writes = False
                read_errors += 1
                print(f"left out {session.name}: {type(error).__name__}")
            if writes:
                selected.append(session)
            else:
                left_out += 1
        if not selected:
            no_session += 1
            continue
        helper_count = sum(len(sessions.helper_files(session)) for session in selected)
        head = f"{package.name}: sessions={len(selected)} helpers={helper_count}"
        try:
            rows = record.rows(package, selected)
        except (sessions.UsageError, sessions.MissingHelper, record.UnmatchedRecord, record.OpenTask, record.OverlappingTasks) as error:
            rejected[type(error).__name__] += 1
            print(f"{head} {_error(error)}")
            continue
        merged = sessions.merge_replies(
            sessions.replies(path) for session in selected for path in (session, *sessions.helper_files(session).values())
        )
        kinds = Counter(row["kind"] for row in rows)
        print(
            f"{head} rows: ok kinds=" + ",".join(f"{kind}:{kinds[kind]}" for kind in ROW_KINDS)
            + " package=" + _totals([row for row in rows if row["kind"] in ("task", "outside")])
            + " other=" + _totals([row for row in rows if row["kind"] == "other"])
            + " merged=" + _totals(merged)
            + " match=" + ",".join(row["match"] for row in rows if row["kind"] == "totals_check")
            + f" incomplete={rows[0]['incomplete']}"
        )
        ok += 1
        break
    print(
        f"tried={tried} ok={ok} rejected=" + ",".join(f"{name}:{count}" for name, count in sorted(rejected.items()))
        + f" no_session_files={no_session} left_out={left_out} left_out_read_errors={read_errors}"
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
