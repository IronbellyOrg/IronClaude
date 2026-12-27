813adeb6040609a2f340d73becd1f7f36ea11f27
Review one task for spec compliance.

Task brief: 
## Task 1: Walk the finished packages and copy the first 12 eligible ones

New module `.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_eligibility.py` (tests first, shown failing, built with `tests/builders.py` and `tests/packages.py`). It takes a `done` folder, a projects folder, a private folder, a list of package names to leave out and a list of session ids to leave out. It refuses a private folder that is not empty. It reuses `realcheck.packages` (newest first by the timestamp in the name), `realcheck.candidates` and `realcheck._writes_record` to find each package's sessions. A package is rejected, with one reason word, when: it has no `progress.md`; it has no session; a candidate file cannot be read (it may be a writer); any selected session or helper file was written in the last hour; a selected session id is on the leave-out list; any running total of a selected session has a count that is not a whole number of 0 or more; a selected session has no running total, has a total that falls (`explore._falls`, run only after the count check), or is not up to date (a main-file reply on a later line than the last total, or a helper reply later than the last main reply); or `record.rows` raises `MissingHelper`, `UnmatchedRecord`, `OpenTask`, `OverlappingTasks` or `UsageError`.

Each selected session file and its `subagents` folder is copied, as soon as its package is accepted, to `<private>/copies/<package>/<project folder>/<session id>.jsonl` and `<private>/copies/<package>/<project folder>/<session id>/subagents/`; the eligibility checks above (all but the one-hour one) are run again on the copies, and a package whose copies fail them is rejected and its copies removed. The walk stops at the 12th accepted package and writes `<private>/walk.json`: the accepted packages newest first with their session ids and the sha256 of every copied file, each rejected package with its reason word, and the names and ids left out. With fewer than 12 it removes the copies and reports the count. It prints package names, session ids, hashes and reason words only.

Acceptance criteria:
- A made-up package each for: a stale total, a falling total, an unmatched record line, a count error in a reply, a non-whole running-total count, a missing helper file, a missing record file, a session written in the last hour; each is rejected with its own reason word.
- Fewer than 12 eligible packages stops the run with no copy left; with 13 eligible ones the 12 newest are taken.
- A private folder that already holds a file is refused.
- A test gives two packages whose sums differ greatly from their totals and both are accepted.
- No message or command text of a made-up session appears in the output or in `walk.json`.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t1-tests.md`), and `./artifacts/t1-red.md` shows the new tests failing before the module.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:79
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- The files frozen by pull request 1985 are not changed: `expcost/sessions.py`, `expcost/record.py`, `expcost/recorderrule.py`, `expcost/savedsum.py`, their two tests and the pass rule. A fault found in one of them stops the work before the freeze and is reported.
- Saved session files are read where they are and copied only under `~/.local/share/exp-cost-recording/recorder-12/` (folder mode 700). Keep no message text and no command text; no session file or copy of one enters the repository.
- No paid model call.
- The walk and its output never compare a session's token sums with its running total. Nothing is scored before the freeze.
- After scoring has started there is no second freeze, no second score, no swap of a package and no change to the rule or the code; a FAIL or a crash is reported as it is.
Start sha: 813adeb6040609a2f340d73becd1f7f36ea11f27
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py b/.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py
index 035476f302..e8071606c2 100644
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py
+++ b/.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py
@@ -40,7 +40,13 @@ def candidates(projects_folder, names, folder_name):
     folders = [path for path in sorted(Path(projects_folder).iterdir()) if path.is_dir() and folder_name in path.name]
     for folder in folders:
         for session in sorted(folder.glob("*.jsonl")):
-            texts = [path.read_bytes() for path in (session, *sessions.helper_files(session).values())]
+            try:
+                texts = [path.read_bytes() for path in (session, *sessions.helper_files(session).values())]
+            except OSError:
+                # An unreadable file may write any record: list it under every name, so the caller meets the error.
+                for name in names:
+                    found[name].append(session)
+                continue
             for name in names:
                 if any(name.encode() in data for data in texts):
                     found[name].append(session)

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py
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

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/tests/test_eligibility.py
"""The walk that picks 12 finished packages without looking at a gap (issue 1666, part 02)."""

import json
import os
import time

import builders as b
import packages as p
import pytest
from expcost import eligibility

OLD = time.time() - 7200


def age(folder):
    for path in folder.rglob("*.jsonl"):
        os.utime(path, (OLD, OLD))


def name(number):
    return f"TASK-WF-made-20260101-{number:06d}"


def make(tmp_path, number, *, total=(3, 0, 0, 3), main=None, lines=None, helper=None, after=(), record=True, sid=None):
    """One package and its one session; the defaults are eligible."""
    done, projects = tmp_path / "done", tmp_path / "projects"
    pkg, sid = name(number), sid or f"s{number}"
    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
    ids = f"{number}-"
    records = main or [
        *p.turn(ids + "1", 0, 1, p.bash("c1", p.start(1), rec=rec)),
        *p.turn(ids + "2", 10, 2, p.bash("c2", p.done(1), rec=rec)),
    ]
    totals = [b.total({"model-a": total})] if total is not None else []
    folder = projects / "-home-x-IronClaude"
    b.write_session(folder, sid, [*records, *totals, *after])
    if helper is not None:
        b.write_helper(folder, sid, "h", helper)
    (done / pkg).mkdir(parents=True, exist_ok=True)
    if record:
        b.write_record(done / pkg, lines or [p.start(1), p.done(1)])
    age(projects)
    return pkg


def walk(tmp_path, **more):
    return eligibility.walk(tmp_path / "done", tmp_path / "projects", tmp_path / "private", **more)


def reasons(result):
    return {row["package"]: row["reason"] for row in result["rejected"]}


def twelve(tmp_path, start=1, **more):
    return [make(tmp_path, number, **more) for number in range(start, start + 12)]


def test_the_twelve_newest_of_thirteen_are_taken_and_copied_with_their_helpers(tmp_path):
    twelve(tmp_path, start=1)
    make(tmp_path, 13, helper=p.turn("13-h", 5, 4))
    got = walk(tmp_path)
    assert [row["package"] for row in got["accepted"]] == [name(n) for n in range(13, 1, -1)]
    assert got["count"] == 12 and got["rejected"] == []
    copies = tmp_path / "private" / "copies" / name(13) / "-home-x-IronClaude"
    assert (copies / "s13.jsonl").is_file() and (copies / "s13" / "subagents" / "agent-h.jsonl").is_file()
    assert sorted(got["accepted"][0]["files"]) == [
        f"{name(13)}/-home-x-IronClaude/s13.jsonl",
        f"{name(13)}/-home-x-IronClaude/s13/subagents/agent-h.jsonl",
    ]
    assert got["accepted"][0]["sessions"] == [{"project": "-home-x-IronClaude", "id": "s13"}]
    assert json.loads((tmp_path / "private" / "walk.json").read_text()) == got
    assert (tmp_path / "private").stat().st_mode & 0o777 == 0o700


def test_fewer_than_twelve_leaves_no_copy(tmp_path):
    for number in range(1, 12):
        make(tmp_path, number)
    got = walk(tmp_path)
    assert got["count"] == 11 and not (tmp_path / "private" / "copies").exists()


def test_each_fault_is_rejected_with_its_own_reason(tmp_path):
    pkg = name(1)
    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
    stale = make(tmp_path, 1, after=p.turn("late", 30, 1))
    falling = make(tmp_path, 2, after=[b.total({"model-a": (1, 0, 0, 1)})])
    unmatched = make(tmp_path, 3, lines=[p.start(1), p.done(1), p.done(2)])
    broken = make(tmp_path, 4, after=[b.other("no-such-type")])
    fraction = make(tmp_path, 5, total=(1.5, 0, 0, 3))
    missing = make(tmp_path, 6, main=[
        *p.turn("6-1", 0, 1, p.bash("c1", p.start(1), rec=rec.replace(pkg, name(6)))),
        *p.turn("6-a", 5, 1, b.agent("a1"), helpers={"a1": "gone"}),
        *p.turn("6-2", 10, 1, p.bash("c2", p.done(1), rec=rec.replace(pkg, name(6)))),
    ])
    no_record = make(tmp_path, 7, record=False)
    recent = make(tmp_path, 8)
    no_total = make(tmp_path, 9, total=None)
    helper_late = make(tmp_path, 10, helper=p.turn("10-h", 99, 1))
    no_session = name(11)
    b.write_record(tmp_path / "done" / no_session, [p.start(1)])
    left = make(tmp_path, 12, sid="left-id")
    os.utime(tmp_path / "projects" / "-home-x-IronClaude" / "s8.jsonl")  # after every make, which ages the files
    got = walk(tmp_path, leave_out_ids=["left-id", "nowhere"])
    assert reasons(got) == {
        stale: "stale-total", falling: "falling-total", unmatched: "unmatched-record", broken: "unreadable",
        fraction: "total-count", missing: "missing-helper", no_record: "no-record", recent: "recent",
        no_total: "no-total", helper_late: "stale-total", no_session: "no-session", left: "left-out-session",
    }
    assert got["left_out_ids"] == {"left-id": True, "nowhere": False}


def test_a_count_error_in_a_reply_is_rejected(tmp_path):
    bad = b.reply("1-bad")
    bad["message"]["usage"]["output_tokens"] = -1
    pkg = name(1)
    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
    make(tmp_path, 1, main=[*p.turn("1-1", 0, 1, p.bash("c1", p.start(1), rec=rec)), bad,
                            *p.turn("1-2", 10, 2, p.bash("c2", p.done(1), rec=rec))])
    assert reasons(walk(tmp_path)) == {pkg: "count-error"}


def test_a_file_that_cannot_be_opened_rejects_instead_of_stopping(tmp_path):
    pkg = make(tmp_path, 1)
    (tmp_path / "projects" / "-home-x-IronClaude" / "gone.jsonl").symlink_to(tmp_path / "nothing")
    assert reasons(walk(tmp_path)) == {pkg: "unreadable"}


@pytest.mark.parametrize("kind", ["broken-link", "no-permission", "record-not-utf-8"])
def test_a_helper_or_record_that_cannot_be_read_rejects_instead_of_stopping(tmp_path, kind):
    pkg = make(tmp_path, 1, helper=p.turn("1-h", 5, 1))
    helpers = tmp_path / "projects" / "-home-x-IronClaude" / "s1" / "subagents"
    if kind == "broken-link":
        (helpers / "agent-gone.jsonl").symlink_to(tmp_path / "nothing")
    elif kind == "no-permission":
        (helpers / "agent-h.jsonl").chmod(0)
    else:
        (tmp_path / "done" / pkg / "progress.md").write_bytes(b"\xff\n")
    assert reasons(walk(tmp_path)) == {pkg: "unreadable"}


@pytest.mark.parametrize("field, value", [("message", "text"), ("timestamp", 5)])
def test_a_badly_formed_reply_line_is_a_count_error(tmp_path, field, value):
    pkg = name(1)
    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
    bad = b.reply("1-bad")
    bad[field] = value
    make(tmp_path, 1, main=[*p.turn("1-1", 0, 1, p.bash("c1", p.start(1), rec=rec)), bad,
                            *p.turn("1-2", 10, 2, p.bash("c2", p.done(1), rec=rec))])
    assert reasons(walk(tmp_path))[pkg] in ("count-error", "unreadable")


def test_a_left_out_package_is_not_walked(tmp_path):
    twelve(tmp_path, start=2)
    make(tmp_path, 14)
    got = walk(tmp_path, leave_out_names=[name(14), "TASK-WF-not-there-20260101-000000"])
    assert name(14) not in [row["package"] for row in got["accepted"]] and got["count"] == 12
    assert got["left_out_packages"] == {name(14): True, "TASK-WF-not-there-20260101-000000": False}


def test_the_size_of_the_gap_is_never_looked_at(tmp_path):
    twelve(tmp_path, total=(10**9, 10**9, 10**9, 10**9))
    assert walk(tmp_path)["count"] == 12


def test_a_private_folder_with_a_file_is_refused(tmp_path):
    make(tmp_path, 1)
    (tmp_path / "private").mkdir()
    (tmp_path / "private" / "old").write_text("x")
    with pytest.raises(eligibility.Refused):
        walk(tmp_path)


def test_the_command_prints_no_text(tmp_path, capsys):
    make(tmp_path, 1)
    args = [str(tmp_path / "done"), str(tmp_path / "projects"), str(tmp_path / "private")]
    assert eligibility.main(args) == 0
    out = capsys.readouterr().out
    assert "count=1" in out and b.MARKER not in out
    assert b.MARKER not in (tmp_path / "private" / "walk.json").read_text()

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

Context from the implementer (facts to check, not conclusions):
- The coordinator approved the plan with four changes to apply before the freeze (orchestration message msg_855489dc1f00): add lines 16 and 18 of parts/03-paired-runner.md to the copied rules; name the full ids of the three left-out exploration sessions and check they matched; state the project-folder name filter used to find sessions; name the file that records the two quoted owner answers. The plan file is not edited.
- Session files under ~/.claude are private: do not read them.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py b/.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py
deleted file mode 100644
index 7b89cdcf97..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py
+++ /dev/null
@@ -1,180 +0,0 @@
-"""Walk finished packages newest first and copy the first 12 eligible ones (issue 1666, part 02).
-
-`python -m expcost.eligibility <tasks done folder> <projects folder> <private folder> [--leave-out <package>]
-[--leave-out-id <session id>]`. It never compares a session's token sums with its running total. It prints and
-stores package names, session ids, file hashes and reason words only.
-"""
-
-import argparse
-import hashlib
-import json
-import shutil
-import sys
-import time
-from pathlib import Path
-
-from expcost import explore, realcheck, record, sessions
-
-WANTED = 12
-RECENT_SECONDS = 3600
-_ROW_ERRORS = (
-    (sessions.MissingHelper, "missing-helper"),
-    (record.UnmatchedRecord, "unmatched-record"),
-    (record.OpenTask, "open-task"),
-    (record.OverlappingTasks, "overlapping-tasks"),
-    (sessions.UsageError, "count-error"),
-)
-
-
-class Refused(Exception):
-    """The walk does not start."""
-
-
-def sha256(path):
-    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
-
-
-def _files(session):
-    """A session file and every helper file under its `subagents` folder."""
-    return [session, *sorted((session.with_suffix("") / "subagents").rglob("*.jsonl"))]
-
-
-def _stale(session, last_total_line):
-    """A main-file reply after the last running total, or a helper reply later than the last main reply."""
-    sessions.replies(session)  # checks the shape of every reply line before the fields are read below
-    last_stamp = ""
-    for number, line in sessions.records(session):
-        if line["type"] != "assistant" or (line.get("message") or {}).get("model") == sessions.SYNTHETIC:
-            continue
-        if number > last_total_line:
-            return True
-        last_stamp = max(last_stamp, line.get("timestamp") or "")
-    return any(
-        reply["last_ts"] > last_stamp
-        for path in sessions.helper_files(session).values()
-        for reply in sessions.replies(path)
-    )
-
-
-def _fault(package, selected):
-    """The reason word a package is rejected for after its sessions are known, or None."""
-    try:
-        for session in selected:
-            totals = sessions.running_totals(session)
-            counts = (n for total in totals for by_kind in total["by_model"].values() for n in by_kind.values())
-            if any(type(n) is not int or n < 0 for n in counts):
-                return "total-count"
-            if not totals:
-                return "no-total"
-            if explore._falls(totals):
-                return "falling-total"
-            if _stale(session, totals[-1]["line"]):
-                return "stale-total"
-        record.rows(package, selected)
-    except tuple(kind for kind, _ in _ROW_ERRORS) as error:
-        return next(word for kind, word in _ROW_ERRORS if isinstance(error, kind))
-    return None
-
-
-def _judge(package, found, leave_out_ids, now):
-    """(reason word or None, the package's sessions)."""
-    if not (package / "progress.md").is_file():
-        return "no-record", []
-    try:
-        selected = [session for session in found if realcheck._writes_record(session, package.name)]
-    except (sessions.UsageError, OSError):
-        return "unreadable", []
-    if not selected:
-        return "no-session", []
-    if any(now - path.stat().st_mtime < RECENT_SECONDS for session in selected for path in _files(session)):
-        return "recent", selected
-    if any(session.stem in leave_out_ids for session in selected):
-        return "left-out-session", selected
-    return _fault(package, selected), selected
-
-
-def _copy(selected, target):
-    """Copy the sessions under `target`, keeping the layout; returns the copied session paths."""
-    copies = []
-    for session in selected:
-        folder = target / session.parent.name
-        folder.mkdir(parents=True, exist_ok=True)
-        copies.append(Path(shutil.copy2(session, folder / session.name)))
-        helpers = session.with_suffix("") / "subagents"
-        if helpers.is_dir():
-            shutil.copytree(helpers, folder / session.stem / "subagents")
-    return copies
-
-
-def walk(done_folder, projects_folder, private, leave_out_names=(), leave_out_ids=(), folder_name="IronClaude"):
-    private = Path(private)
-    if private.exists() and any(private.iterdir()):
-        raise Refused(f"the private folder is not empty: {private}")
-    private.mkdir(parents=True, exist_ok=True)
-    private.chmod(0o700)
-    every = realcheck.packages(done_folder)
-    chosen = [path for path in every if path.name not in leave_out_names]
-    found = realcheck.candidates(projects_folder, [path.name for path in chosen], folder_name)
-    ids = {
-        path.stem
-        for folder in Path(projects_folder).iterdir() if folder.is_dir() and folder_name in folder.name
-        for path in folder.glob("*.jsonl")
-    }
-    accepted, rejected, now = [], [], time.time()
-    copies = private / "copies"
-    for package in chosen:
-        reason, selected = _judge(package, found[package.name], leave_out_ids, now)
-        if reason is None:
-            target = copies / package.name
-            copied = _copy(selected, target)
-            # The same checks on what was copied: a source that changed in between cannot slip in.
-            reason = _fault(package, copied)
-            if reason is not None:
-                shutil.rmtree(target)
-        if reason is not None:
-            rejected.append({"package": package.name, "reason": reason})
-            continue
-        accepted.append({
-            "package": package.name,
-            "sessions": [{"project": path.parent.name, "id": path.stem} for path in copied],
-            "files": {
-                str(path.relative_to(copies)): sha256(path) for path in sorted(target.rglob("*")) if path.is_file()
-            },
-        })
-        if len(accepted) == WANTED:
-            break
-    if len(accepted) < WANTED and copies.exists():
-        shutil.rmtree(copies)
-    names = {path.name for path in every}
-    result = {
-        "folder_filter": folder_name,
-        "count": len(accepted),
-        "accepted": accepted,
-        "rejected": rejected,
-        "left_out_packages": {name: name in names for name in leave_out_names},
-        "left_out_ids": {ident: ident in ids for ident in leave_out_ids},
-    }
-    (private / "walk.json").write_text(json.dumps(result, indent=1, sort_keys=True) + "\n")
-    return result
-
-
-def main(argv):
-    parser = argparse.ArgumentParser(prog="expcost.eligibility")
-    parser.add_argument("done_folder")
-    parser.add_argument("projects_folder")
-    parser.add_argument("private")
-    parser.add_argument("--leave-out", action="append", default=[])
-    parser.add_argument("--leave-out-id", action="append", default=[])
-    parser.add_argument("--name", default="IronClaude", help="what the name of a projects folder of this repository holds")
-    args = parser.parse_args(argv)
-    result = walk(args.done_folder, args.projects_folder, args.private, args.leave_out, args.leave_out_id, args.name)
-    for row in result["accepted"]:
-        print("accepted", row["package"], " ".join(session["id"] for session in row["sessions"]))
-    for row in result["rejected"]:
-        print("rejected", row["package"], row["reason"])
-    print(f"count={result['count']} filter={args.name} left_out_ids={json.dumps(result['left_out_ids'])}")
-    return 0
-
-
-if __name__ == "__main__":
-    sys.exit(main(sys.argv[1:]))
diff --git a/.dev/eval-workspaces/exp-cost-recording/tests/test_eligibility.py b/.dev/eval-workspaces/exp-cost-recording/tests/test_eligibility.py
deleted file mode 100644
index 8d14afbbcf..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/tests/test_eligibility.py
+++ /dev/null
@@ -1,166 +0,0 @@
-"""The walk that picks 12 finished packages without looking at a gap (issue 1666, part 02)."""
-
-import json
-import os
-import time
-
-import builders as b
-import packages as p
-import pytest
-from expcost import eligibility
-
-OLD = time.time() - 7200
-
-
-def age(folder):
-    for path in folder.rglob("*.jsonl"):
-        os.utime(path, (OLD, OLD))
-
-
-def name(number):
-    return f"TASK-WF-made-20260101-{number:06d}"
-
-
-def make(tmp_path, number, *, total=(3, 0, 0, 3), main=None, lines=None, helper=None, after=(), record=True, sid=None):
-    """One package and its one session; the defaults are eligible."""
-    done, projects = tmp_path / "done", tmp_path / "projects"
-    pkg, sid = name(number), sid or f"s{number}"
-    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
-    ids = f"{number}-"
-    records = main or [
-        *p.turn(ids + "1", 0, 1, p.bash("c1", p.start(1), rec=rec)),
-        *p.turn(ids + "2", 10, 2, p.bash("c2", p.done(1), rec=rec)),
-    ]
-    totals = [b.total({"model-a": total})] if total is not None else []
-    folder = projects / "-home-x-IronClaude"
-    b.write_session(folder, sid, [*records, *totals, *after])
-    if helper is not None:
-        b.write_helper(folder, sid, "h", helper)
-    (done / pkg).mkdir(parents=True, exist_ok=True)
-    if record:
-        b.write_record(done / pkg, lines or [p.start(1), p.done(1)])
-    age(projects)
-    return pkg
-
-
-def walk(tmp_path, **more):
-    return eligibility.walk(tmp_path / "done", tmp_path / "projects", tmp_path / "private", **more)
-
-
-def reasons(result):
-    return {row["package"]: row["reason"] for row in result["rejected"]}
-
-
-def twelve(tmp_path, start=1, **more):
-    return [make(tmp_path, number, **more) for number in range(start, start + 12)]
-
-
-def test_the_twelve_newest_of_thirteen_are_taken_and_copied_with_their_helpers(tmp_path):
-    twelve(tmp_path, start=1)
-    make(tmp_path, 13, helper=p.turn("13-h", 5, 4))
-    got = walk(tmp_path)
-    assert [row["package"] for row in got["accepted"]] == [name(n) for n in range(13, 1, -1)]
-    assert got["count"] == 12 and got["rejected"] == []
-    copies = tmp_path / "private" / "copies" / name(13) / "-home-x-IronClaude"
-    assert (copies / "s13.jsonl").is_file() and (copies / "s13" / "subagents" / "agent-h.jsonl").is_file()
-    assert sorted(got["accepted"][0]["files"]) == [
-        f"{name(13)}/-home-x-IronClaude/s13.jsonl",
-        f"{name(13)}/-home-x-IronClaude/s13/subagents/agent-h.jsonl",
-    ]
-    assert got["accepted"][0]["sessions"] == [{"project": "-home-x-IronClaude", "id": "s13"}]
-    assert json.loads((tmp_path / "private" / "walk.json").read_text()) == got
-    assert (tmp_path / "private").stat().st_mode & 0o777 == 0o700
-
-
-def test_fewer_than_twelve_leaves_no_copy(tmp_path):
-    for number in range(1, 12):
-        make(tmp_path, number)
-    got = walk(tmp_path)
-    assert got["count"] == 11 and not (tmp_path / "private" / "copies").exists()
-
-
-def test_each_fault_is_rejected_with_its_own_reason(tmp_path):
-    pkg = name(1)
-    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
-    stale = make(tmp_path, 1, after=p.turn("late", 30, 1))
-    falling = make(tmp_path, 2, after=[b.total({"model-a": (1, 0, 0, 1)})])
-    unmatched = make(tmp_path, 3, lines=[p.start(1), p.done(1), p.done(2)])
-    broken = make(tmp_path, 4, after=[b.other("no-such-type")])
-    fraction = make(tmp_path, 5, total=(1.5, 0, 0, 3))
-    missing = make(tmp_path, 6, main=[
-        *p.turn("6-1", 0, 1, p.bash("c1", p.start(1), rec=rec.replace(pkg, name(6)))),
-        *p.turn("6-a", 5, 1, b.agent("a1"), helpers={"a1": "gone"}),
-        *p.turn("6-2", 10, 1, p.bash("c2", p.done(1), rec=rec.replace(pkg, name(6)))),
-    ])
-    no_record = make(tmp_path, 7, record=False)
-    recent = make(tmp_path, 8)
-    no_total = make(tmp_path, 9, total=None)
-    helper_late = make(tmp_path, 10, helper=p.turn("10-h", 99, 1))
-    no_session = name(11)
-    b.write_record(tmp_path / "done" / no_session, [p.start(1)])
-    left = make(tmp_path, 12, sid="left-id")
-    os.utime(tmp_path / "projects" / "-home-x-IronClaude" / "s8.jsonl")  # after every make, which ages the files
-    got = walk(tmp_path, leave_out_ids=["left-id", "nowhere"])
-    assert reasons(got) == {
-        stale: "stale-total", falling: "falling-total", unmatched: "unmatched-record", broken: "unreadable",
-        fraction: "total-count", missing: "missing-helper", no_record: "no-record", recent: "recent",
-        no_total: "no-total", helper_late: "stale-total", no_session: "no-session", left: "left-out-session",
-    }
-    assert got["left_out_ids"] == {"left-id": True, "nowhere": False}
-
-
-def test_a_count_error_in_a_reply_is_rejected(tmp_path):
-    bad = b.reply("1-bad")
-    bad["message"]["usage"]["output_tokens"] = -1
-    pkg = name(1)
-    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
-    make(tmp_path, 1, main=[*p.turn("1-1", 0, 1, p.bash("c1", p.start(1), rec=rec)), bad,
-                            *p.turn("1-2", 10, 2, p.bash("c2", p.done(1), rec=rec))])
-    assert reasons(walk(tmp_path)) == {pkg: "count-error"}
-
-
-def test_a_file_that_cannot_be_opened_rejects_instead_of_stopping(tmp_path):
-    pkg = make(tmp_path, 1)
-    (tmp_path / "projects" / "-home-x-IronClaude" / "gone.jsonl").symlink_to(tmp_path / "nothing")
-    assert reasons(walk(tmp_path)) == {pkg: "unreadable"}
-
-
-@pytest.mark.parametrize("field, value", [("message", "text"), ("timestamp", 5)])
-def test_a_badly_formed_reply_line_is_a_count_error(tmp_path, field, value):
-    pkg = name(1)
-    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
-    bad = b.reply("1-bad")
-    bad[field] = value
-    make(tmp_path, 1, main=[*p.turn("1-1", 0, 1, p.bash("c1", p.start(1), rec=rec)), bad,
-                            *p.turn("1-2", 10, 2, p.bash("c2", p.done(1), rec=rec))])
-    assert reasons(walk(tmp_path))[pkg] in ("count-error", "unreadable")
-
-
-def test_a_left_out_package_is_not_walked(tmp_path):
-    twelve(tmp_path, start=2)
-    make(tmp_path, 14)
-    got = walk(tmp_path, leave_out_names=[name(14), "TASK-WF-not-there-20260101-000000"])
-    assert name(14) not in [row["package"] for row in got["accepted"]] and got["count"] == 12
-    assert got["left_out_packages"] == {name(14): True, "TASK-WF-not-there-20260101-000000": False}
-
-
-def test_the_size_of_the_gap_is_never_looked_at(tmp_path):
-    twelve(tmp_path, total=(10**9, 10**9, 10**9, 10**9))
-    assert walk(tmp_path)["count"] == 12
-
-
-def test_a_private_folder_with_a_file_is_refused(tmp_path):
-    make(tmp_path, 1)
-    (tmp_path / "private").mkdir()
-    (tmp_path / "private" / "old").write_text("x")
-    with pytest.raises(eligibility.Refused):
-        walk(tmp_path)
-
-
-def test_the_command_prints_no_text(tmp_path, capsys):
-    make(tmp_path, 1)
-    args = [str(tmp_path / "done"), str(tmp_path / "projects"), str(tmp_path / "private")]
-    assert eligibility.main(args) == 0
-    out = capsys.readouterr().out
-    assert "count=1" in out and b.MARKER not in out
-    assert b.MARKER not in (tmp_path / "private" / "walk.json").read_text()

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py:116 anchor="a candidate file cannot be read (it may be a writer)" chk=n,n,n,y family=unreadable-candidate-crash fix=Catch OSError in realcheck.candidates and list that session under every name; add a test. first=A1 origin=new: An unopenable session or helper file stops the walk instead of rejecting.
Saved-probe re-check hit locations (may be empty): 
after: hit lines eligibility.py:85 eligibility.py:95 realcheck.py:45 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
