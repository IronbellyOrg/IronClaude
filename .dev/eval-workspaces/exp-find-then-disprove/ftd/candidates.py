"""List every past task change that qualifies as a case (SPEC.md FR-02).

Reads the finished ledgers of a clone and asks `git` about their snapshots. This is the only
module of the folder that starts a process: `git`, with a fixed argument list, never through a
shell, and with the settings and attributes files of the user and of the machine switched off.
"""

import os
import re
import subprocess
from pathlib import Path
from typing import NamedTuple

from . import casecheck

FORMAT = "ftd-candidate/1"
# Why a task start is no candidate: the first of these that applies, checked in this order.
REASONS = ("repeated-start", "last-task", "no-snapshot-id", "not-first-pass", "no-files", "snapshot-gone", "binary-file")
REASONS += ("no-added-line", "size", "no-code", "other-file-changed", "diff-unreadable", "case-size", "secret-scan")
_EVENT = re.compile(r"T([0-9A-Za-z.-]+): (?:(start|complete|blocked|retry|halt)\b|Ruling:)")
_ID = re.compile(r"[0-9a-f]{40}")
# Pinned, so that the text and the line counts do not depend on the settings of the clone.
_PINNED = ("-c", "diff.noprefix=false", "-c", "diff.mnemonicPrefix=false", "-c", "diff.suppressBlankEmpty=false")
_PINNED += ("-c", "core.quotepath=on", "diff", "--no-renames")
_TEXT = ("--no-color", "--no-ext-diff", "--no-textconv", "--src-prefix=a/", "--dst-prefix=b/", "--unified=3")
_TEXT += ("--inter-hunk-context=0", "--diff-algorithm=myers", "--indent-heuristic", "--full-index")
_COUNTS = ("--numstat", "-z", "--no-ext-diff", "--no-textconv", "--diff-algorithm=myers", "--indent-heuristic")


class CandidateError(Exception):
    """A `git` call failed: the folder is no git repository, or a snapshot id cannot be used."""


class Start(NamedTuple):
    """One `start` line of a ledger: the task id, the two snapshot ids as written, the event lines between."""

    task: str
    start: str
    end: object  # None: no later `start` line in the ledger
    events: list


def read_ledger(text):
    """The `start` lines of one ledger, in their order; the range of each ends at the next one."""
    found = []
    for line in text.split("\n"):
        event = _EVENT.match(line)
        if event and event.group(2) == "start":
            snapshot = line.partition(" sha=")[2]
            if found:
                found[-1] = found[-1]._replace(end=snapshot)
            found.append(Start(event.group(1), snapshot, None, []))
        elif event and found:
            found[-1].events.append(line)
    return found


def _git(repository, *arguments, may_fail=False):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    # literal: a listed file name is never read as a pattern or as a `:(...)` prefix of git
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_ATTR_NOSYSTEM="1", GIT_LITERAL_PATHSPECS="1")
    command = ["git", "-C", str(repository), "-c", f"core.attributesFile={os.devnull}", *arguments]
    done = subprocess.run(command, env=env, capture_output=True, check=False)
    if done.returncode and not may_fail:
        name = next(word for word in arguments if word in ("diff", "rev-parse"))
        raise CandidateError(f"git {name} failed with exit code {done.returncode} in {repository}")
    return done


def _diff(repository, start, end, files):
    if not (_ID.fullmatch(start) and _ID.fullmatch(end)):  # checked before an id is given to git
        raise CandidateError("a snapshot id is not 40 characters from 0-9a-f")
    return _git(repository, *_PINNED, *_TEXT, start, end, "--", *files).stdout


def diff_text(repository, record):
    """The diff text of a candidate: what the last three rules read, and what a case saves as change.diff."""
    data = _diff(repository, record["start_snapshot"], record["end_snapshot"], record["files"])
    return data.decode("utf-8")  # read as bytes and decoded strictly


def _is_code(path):
    return path.endswith((".py", ".sh")) and "tests" not in path.split("/")[:-1]


def _outcome(repository, entry, repeated, has_tree):
    """The reason why this task start is no candidate, or the fields of its candidate record."""
    task, start, end, events = entry
    if repeated:
        return "repeated-start"
    if end is None:
        return "last-task"
    if not (_ID.fullmatch(start) and _ID.fullmatch(end)):
        return "no-snapshot-id"
    if len(events) != 1 or events[0].split(" ")[:3] != [f"T{task}:", "complete", "verdict=compliant"]:
        return "not-first-pass"
    _, found, listed = events[0].rpartition(" files=")
    # a path that starts with ./ or .dev/tasks/ is a record of the package, not a file of the change
    files = [path for path in listed.split(",") if found and path and not path.startswith(("./", ".dev/tasks/"))]
    if not files:
        return "no-files"
    if not (has_tree(start) and has_tree(end)):
        return "snapshot-gone"
    counted = _git(repository, *_PINNED, *_COUNTS, start, end, "--", *files).stdout
    rows = [row.split(b"\t", 2) for row in counted.split(b"\0") if row]
    if any(row[0] == b"-" for row in rows):
        return "binary-file"
    added = sum(int(row[0]) for row in rows)
    changed = added + sum(int(row[1]) for row in rows)
    if not added:
        return "no-added-line"  # a planted defect needs an added line (FR-06)
    if not 20 <= changed <= 60:
        return "size"
    if not any(_is_code(os.fsdecode(row[2])) for row in rows):
        return "no-code"
    names = _git(repository, *_PINNED, "--name-only", "-z", start, end).stdout.split(b"\0")
    own = {path.encode("utf-8") for path in files}
    if any(name and name not in own and not name.startswith(b".dev/") for name in names):
        return "other-file-changed"
    data = _diff(repository, start, end, files)
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return "diff-unreadable"
    if casecheck.diff_rule(text)[0]:
        return "diff-unreadable"
    if casecheck.size_rule(b"", data, ""):  # the diff alone is over the case limit
        return "case-size"
    if casecheck.secret_lines(text):
        return "secret-scan"
    return {"task": f"T{task}", "start_snapshot": start, "end_snapshot": end, "changed_lines": changed, "files": files}


def build(repository):
    """The candidate records of the clone, sorted by package and task, and the counts in their fixed order."""
    top = Path(_git(repository, "rev-parse", "--show-toplevel").stdout.decode("utf-8").rstrip("\n"))
    trees = {}

    def has_tree(snapshot):
        if snapshot not in trees:  # a failing call here means: the clone no longer holds the snapshot
            trees[snapshot] = not _git(top, "cat-file", "-e", snapshot + "^{tree}", may_fail=True).returncode
        return trees[snapshot]

    ledgers = sorted(top.glob(".dev/tasks/done/*/progress.md"))
    records, starts, tally = [], 0, dict.fromkeys(REASONS, 0)
    for ledger in ledgers:
        entries = read_ledger(ledger.read_text(encoding="utf-8"))
        tasks = [entry.task for entry in entries]
        starts += len(entries)
        for entry in entries:
            found = _outcome(top, entry, tasks.count(entry.task) > 1, has_tree)
            if isinstance(found, str):
                tally[found] += 1
            else:
                records.append({"format": FORMAT, "package": ledger.parent.name, **found})
    records.sort(key=lambda record: (record["package"], record["task"]))
    packages = len({record["package"] for record in records})
    counts = [("ledgers", len(ledgers)), ("task-starts", starts), ("candidates", len(records))]
    return records, [*counts, ("packages-with-candidate", packages), *tally.items()]
