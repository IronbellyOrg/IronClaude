484cb6c5a665896288a71e4fec6aaa939cb7ae7d
Review one task for spec compliance.

Task brief: 
## Task 2: Freeze and score

Depends on: Task 1

New module `.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_verdict.py`, two commands. The marker is the fixed path `~/.local/share/exp-cost-recording/scoring-started`, whatever the arguments; tests set `HOME` to a temporary folder (R2).

`freeze <private> <freeze file> <named files...>` refuses when the marker exists, when `<private>/walk.json` does not list exactly 12 packages with at least one session each, or when the files under `<private>/copies/` are not exactly those `walk.json` lists, with the same hashes. It writes the sha256 of every named file, of `walk.json` and of every copy.

`score <private> <freeze file> <verdict file>` refuses when the marker exists, or when any frozen hash differs, or a file under `copies/` is missing or extra. It then creates the marker with an exclusive create, before the first row. It runs `recorderrule.judge` on exactly the sessions `walk.json` lists; a helper file is never judged as a session. Any error raised for a session becomes a `fail` row naming the error's type, and a refused row is written with its `refused` text. The verdict is PASS only when 12 packages were scored, each with at least one session, and every session is `pass`; otherwise FAIL. It then checks every frozen hash again; if that check fails the verdict is FAIL (R3). It writes the verdict file: the verdict, one row per package and session with F, R, T per model and token kind, the result and the reasons, every rejected package with its reason from `walk.json`, the result of the second hash check, and that a reply missing from the saved files is caught only above 3%.

Acceptance criteria:
- A test each for: all pass gives PASS; one failing session gives FAIL; a `not-checked` session gives FAIL; an error raised while judging gives FAIL; a frozen hash that differs at the second check gives FAIL (R3); a `walk.json` with no sessions is refused; a changed frozen file is refused; an added or removed copy is refused; a second score with another private folder and verdict path is refused (R2); a score after a crash is refused; a freeze after a score is refused.
- One test runs walk, freeze and score together on made-up packages with a helper file, and another removes from one session a reply worth more than 3% of its total before the walk and gets FAIL.
- `recorderrule.judge` is unchanged and its tests pass.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t2-tests.md`), and `./artifacts/t2-red.md` shows the new tests failing before the module.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:60
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- The files frozen by pull request 1985 are not changed: `expcost/sessions.py`, `expcost/record.py`, `expcost/recorderrule.py`, `expcost/savedsum.py`, their two tests and the pass rule. A fault found in one of them stops the work before the freeze and is reported.
- Saved session files are read where they are and copied only under `~/.local/share/exp-cost-recording/recorder-12/` (folder mode 700). Keep no message text and no command text; no session file or copy of one enters the repository.
- No paid model call.
- The walk and its output never compare a session's token sums with its running total. Nothing is scored before the freeze.
- After scoring has started there is no second freeze, no second score, no swap of a package and no change to the rule or the code; a FAIL or a crash is reported as it is.
Start sha: 484cb6c5a665896288a71e4fec6aaa939cb7ae7d
Diff against the start snapshot: 

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/expcost/verdict.py
"""Freeze the 12 copied packages and score the recorder on them once (issue 1666, part 02).

`python -m expcost.verdict freeze <private folder> <freeze file> <named files...>`
`python -m expcost.verdict score <private folder> <freeze file> <verdict file>`

Both refuse once scoring has started anywhere on this machine. The files written hold names, ids, model names,
counts, hashes and reason words only.
"""

import json
import sys
from pathlib import Path

from expcost import recorderrule, sessions
from expcost.eligibility import WANTED, sha256

FENCE = "```"


class Refused(Exception):
    """A freeze or a score that does not happen."""


def marker():
    """The one mark that scoring has started; no argument moves it."""
    return Path.home() / ".local/share/exp-cost-recording/scoring-started"


def _walk(private):
    walk = json.loads((private / "walk.json").read_text())
    accepted = walk["accepted"]
    if len(accepted) != WANTED or not all(row["sessions"] for row in accepted):
        raise Refused(f"walk.json does not list {WANTED} packages with at least one session each")
    return walk


def _copies(private):
    folder = private / "copies"
    return {str(path.relative_to(folder)): sha256(path) for path in folder.rglob("*") if path.is_file()}


def freeze(private, freeze_file, named):
    private, freeze_file = Path(private), Path(freeze_file)
    if marker().exists():
        raise Refused("scoring has started: there is no second freeze")
    walk = _walk(private)
    listed = {name: digest for row in walk["accepted"] for name, digest in row["files"].items()}
    copies = _copies(private)
    if copies != listed:
        raise Refused("the copies are not exactly the files walk.json lists, with the same hashes")
    frozen = {
        "walk.json": sha256(private / "walk.json"),
        "named": {str(path): sha256(path) for path in named},
        "copies": copies,
    }
    freeze_file.write_text(
        "# Freeze before the recorder verdict (issue 1666, part 02)\n\n"
        f"{len(frozen['named'])} named files, `walk.json` and {len(copies)} copied session files.\n\n"
        f"{FENCE}json\n{json.dumps(frozen, indent=1, sort_keys=True)}\n{FENCE}\n"
    )


def _matches(path, digest):
    try:
        return sha256(path) == digest
    except OSError:  # gone or unreadable is a difference, never a crash after the scoring mark
        return False


def _differences(private, frozen):
    """The names of what no longer matches the freeze."""
    found = [name for name, digest in frozen["named"].items() if not _matches(name, digest)]
    if not _matches(private / "walk.json", frozen["walk.json"]):
        found.append("walk.json")
    try:
        copies = _copies(private)
    except OSError:
        return [*found, "copies"]
    return found + sorted(name for name in {*copies, *frozen["copies"]} if copies.get(name) != frozen["copies"].get(name))


def _row(private, package, session):
    path = private / "copies" / package / session["project"] / (session["id"] + ".jsonl")
    try:
        judged = recorderrule.judge(path)
    except Exception as error:  # every fault of one session is a fail row; only the type is kept
        judged = {"result": "fail", "error": type(error).__name__}
    return {"package": package, **judged, "session": session["id"]}


def _table(rows):
    lines = ["| Package | Session | Result | Model | Sum | New input | Cached read | Cache write | Output |",
             "|---|---|---|---|---|---|---|---|---|"]
    for row in rows:
        head = f"| {row['package']} | {row['session']} | {row['result']} |"
        for model, figures in sorted(row.get("models", {}).items()):
            for name in ("F", "R", "T"):
                counts = " | ".join(str(figures[name][kind]) for kind in sessions.TOKEN_NAMES)
                lines.append(f"{head} {model} | {name} | {counts} |")
        if not row.get("models"):
            lines.append(f"{head} - | - | - | - | - | - |")
    return lines


def _report(verdict, walk, rows, differences):
    reasons = [
        f"- {row['package']} {row['session']}: {reason}"
        for row in rows
        for reason in [*row.get("reasons", []), *([row["refused"]] if "refused" in row else []),
                       *([row["error"]] if "error" in row else [])]
    ]
    return "\n".join([
        "# Recorder verdict (issue 1666, part 02)",
        "",
        f"**Verdict: {verdict}**",
        "",
        "PASS needs 12 packages in which every session passes the frozen rule. A PASS does not show that nothing is "
        "missing: a reply absent from the saved files is caught only above 3%.",
        "",
        "Frozen hashes after scoring: " + ("all still match." if not differences else "DIFFER: " + ", ".join(differences)),
        "",
        "## Every package and session",
        "",
        "F is the saved-reply sum, R the recorder's sum, T the client's running total.",
        "",
        *_table(rows),
        "",
        "## Reasons for every fail",
        "",
        *(reasons or ["None."]),
        "",
        "## Rejected packages",
        "",
        "| Package | Reason |",
        "|---|---|",
        *[f"| {row['package']} | {row['reason']} |" for row in walk["rejected"]],
        "",
    ])


def score(private, freeze_file, verdict_file):
    private, verdict_file = Path(private), Path(verdict_file)
    if marker().exists():
        raise Refused("scoring has started: there is no second score")
    if verdict_file.exists():
        raise Refused("the verdict file exists")
    text = Path(freeze_file).read_text()
    frozen = json.loads(text.split(f"{FENCE}json\n", 1)[1].rsplit(FENCE, 1)[0])
    differences = _differences(private, frozen)
    if differences:
        raise Refused("differs from the freeze: " + ", ".join(differences))
    walk = _walk(private)
    # The verdict file is opened before the mark: a path that cannot be written must not spend the one scoring.
    try:
        out = open(verdict_file, "x")
    except OSError as error:
        raise Refused(f"the verdict file cannot be created: {type(error).__name__}") from None
    with out:
        try:
            marker().parent.mkdir(parents=True, exist_ok=True)
            with open(marker(), "x") as handle:  # fails when another run got here first
                handle.write(str(verdict_file) + "\n")
        except OSError as error:
            verdict_file.unlink()
            raise Refused(f"the scoring mark cannot be created: {type(error).__name__}") from None
        rows = [_row(private, row["package"], session) for row in walk["accepted"] for session in row["sessions"]]
        after = _differences(private, frozen)
        verdict = "PASS" if not after and all(row["result"] == "pass" for row in rows) else "FAIL"
        out.write(_report(verdict, walk, rows, after))
    return {"verdict": verdict, "rows": rows, "hashes_still_match": not after}


def main(argv):
    try:
        if argv[0] == "freeze":
            freeze(argv[1], argv[2], argv[3:])
            print("frozen")
        elif argv[0] == "score":
            print("verdict", score(argv[1], argv[2], argv[3])["verdict"])
        else:
            raise Refused("first argument is freeze or score")
    except Refused as error:
        print(f"refused: {error}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/tests/test_verdict.py
"""The freeze over the 12 copied packages and the one scoring of the recorder (issue 1666, part 02)."""

import json
import shutil
from pathlib import Path

import builders as b
import pytest
import test_eligibility as made
from expcost import eligibility, verdict


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))


def walked(tmp_path, private="private", **one):
    """Twelve made-up packages walked into a private folder; `one` changes the newest of them."""
    for number in range(1, 12):
        made.make(tmp_path, number)
    made.make(tmp_path, 12, **one)
    folder = tmp_path / private
    got = eligibility.walk(tmp_path / "done", tmp_path / "projects", folder)
    assert got["count"] == 12
    return folder


def frozen(tmp_path, private):
    rules = tmp_path / "rules.md"
    rules.write_text("rule\n")
    record = tmp_path / "freeze.md"
    verdict.freeze(private, record, [rules])
    return record


def scored(tmp_path, private, record, name="verdict.md"):
    result = verdict.score(private, record, tmp_path / name)
    assert (tmp_path / name).is_file()
    return result


def a_copy(private):
    return sorted((private / "copies").rglob("s12.jsonl"))[0]


def refroze(private):
    """Write the walk's hashes again after a test changed a copy, as if the walk had copied that."""
    walk = json.loads((private / "walk.json").read_text())
    for row in walk["accepted"]:
        row["files"] = {name: eligibility.sha256(private / "copies" / name) for name in row["files"]}
    (private / "walk.json").write_text(json.dumps(walk))


def test_all_pass_gives_pass_with_a_helper_file_judged_only_as_part_of_its_session(tmp_path):
    private = walked(tmp_path, total=(7, 0, 0, 7), helper=made.p.turn("12-h", 5, 4))
    got = scored(tmp_path, private, frozen(tmp_path, private))
    assert got["verdict"] == "PASS" and got["hashes_still_match"] is True
    assert len(got["rows"]) == 12 and [row["result"] for row in got["rows"]] == ["pass"] * 12
    text = (tmp_path / "verdict.md").read_text()
    assert "PASS" in text and made.name(12) in text and b.MARKER not in text
    assert "above 3%" in text


def test_a_reply_removed_before_the_walk_gives_fail(tmp_path):
    private = walked(tmp_path, total=(4, 0, 0, 4))  # the session's replies add up to 3
    got = scored(tmp_path, private, frozen(tmp_path, private))
    assert got["verdict"] == "FAIL"
    assert [row["result"] for row in got["rows"]].count("fail") == 1


def test_a_session_without_a_total_gives_fail(tmp_path):
    private = walked(tmp_path)
    path = a_copy(private)
    path.write_text("".join(line for line in path.read_text().splitlines(True) if "cost-state" not in line))
    refroze(private)
    got = scored(tmp_path, private, frozen(tmp_path, private))
    assert got["verdict"] == "FAIL" and "not-checked" in [row["result"] for row in got["rows"]]


def test_an_error_while_judging_gives_fail(tmp_path, monkeypatch):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)

    def boom(path):
        raise OSError(b.MARKER)

    monkeypatch.setattr(verdict.recorderrule, "judge", boom)
    got = scored(tmp_path, private, record)
    assert got["verdict"] == "FAIL" and got["rows"][0]["error"] == "OSError"
    assert b.MARKER not in (tmp_path / "verdict.md").read_text()


def test_a_hash_that_differs_after_scoring_gives_fail(tmp_path, monkeypatch):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    real = verdict.recorderrule.judge

    def and_change(path):
        (tmp_path / "rules.md").write_text("another\n")
        return real(path)

    monkeypatch.setattr(verdict.recorderrule, "judge", and_change)
    got = scored(tmp_path, private, record)
    assert got["verdict"] == "FAIL" and got["hashes_still_match"] is False


def test_a_verdict_path_that_cannot_be_written_spends_nothing(tmp_path):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    with pytest.raises(verdict.Refused):
        verdict.score(private, record, tmp_path / "no-such-folder" / "verdict.md")
    assert not verdict.marker().exists()


@pytest.mark.parametrize("gone", ["walk.json", "rules.md", "copy"])
def test_a_file_removed_while_judging_gives_a_written_fail(tmp_path, monkeypatch, gone):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    real = verdict.recorderrule.judge
    target = {"walk.json": private / "walk.json", "rules.md": tmp_path / "rules.md", "copy": a_copy(private)}[gone]

    def and_remove(path):
        got = real(path)
        if Path(path).stem == "s1":  # the last session judged, so every one was read first
            target.unlink()
        return got

    monkeypatch.setattr(verdict.recorderrule, "judge", and_remove)
    got = scored(tmp_path, private, record)
    assert got["verdict"] == "FAIL" and got["hashes_still_match"] is False


def test_a_walk_with_no_session_is_refused(tmp_path):
    private = walked(tmp_path)
    walk = json.loads((private / "walk.json").read_text())
    walk["accepted"][0]["sessions"] = []
    (private / "walk.json").write_text(json.dumps(walk))
    with pytest.raises(verdict.Refused):
        frozen(tmp_path, private)


def test_fewer_than_twelve_is_refused(tmp_path):
    made.make(tmp_path, 1)
    private = tmp_path / "private"
    eligibility.walk(tmp_path / "done", tmp_path / "projects", private)
    with pytest.raises(verdict.Refused):
        frozen(tmp_path, private)


@pytest.mark.parametrize("change", ["named", "copy", "walk", "added", "removed"])
def test_a_changed_added_or_removed_file_is_refused(tmp_path, change):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    if change == "named":
        (tmp_path / "rules.md").write_text("another\n")
    elif change == "copy":
        a_copy(private).write_text("{}\n")
    elif change == "walk":
        (private / "walk.json").write_text((private / "walk.json").read_text() + " ")
    elif change == "added":
        (a_copy(private).parent / "extra.jsonl").write_text("{}\n")
    else:
        a_copy(private).unlink()
    with pytest.raises(verdict.Refused):
        verdict.score(private, record, tmp_path / "verdict.md")
    assert not (tmp_path / "verdict.md").exists() and not verdict.marker().exists()


def test_a_second_score_or_freeze_is_refused_whatever_the_folders(tmp_path):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    other = tmp_path / "other"
    shutil.copytree(private, other)
    second = tmp_path / "freeze-2.md"
    verdict.freeze(other, second, [])
    scored(tmp_path, private, record)
    with pytest.raises(verdict.Refused):
        verdict.score(other, second, tmp_path / "verdict-2.md")
    with pytest.raises(verdict.Refused):
        verdict.freeze(other, tmp_path / "freeze-3.md", [])


def test_a_score_after_a_crash_is_refused(tmp_path, monkeypatch):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)

    def crash(path):
        raise KeyboardInterrupt

    monkeypatch.setattr(verdict.recorderrule, "judge", crash)
    with pytest.raises(KeyboardInterrupt):
        verdict.score(private, record, tmp_path / "verdict.md")
    monkeypatch.undo()
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    with pytest.raises(verdict.Refused):
        verdict.score(private, record, tmp_path / "verdict.md")


def test_the_command_runs_both_steps(tmp_path, capsys):
    private = walked(tmp_path)
    record, out = tmp_path / "freeze.md", tmp_path / "verdict.md"
    assert verdict.main(["freeze", str(private), str(record), str(tmp_path / "done" / made.name(1) / "progress.md")]) == 0
    assert verdict.main(["score", str(private), str(record), str(out)]) == 0
    assert "PASS" in capsys.readouterr().out
    assert verdict.main(["score", str(private), str(record), str(out)]) == 2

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
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py b/.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py
deleted file mode 100644
index 1be7f767e1..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py
+++ /dev/null
@@ -1,170 +0,0 @@
-"""Freeze the 12 copied packages and score the recorder on them once (issue 1666, part 02).
-
-`python -m expcost.verdict freeze <private folder> <freeze file> <named files...>`
-`python -m expcost.verdict score <private folder> <freeze file> <verdict file>`
-
-Both refuse once scoring has started anywhere on this machine. The files written hold names, ids, model names,
-counts, hashes and reason words only.
-"""
-
-import json
-import sys
-from pathlib import Path
-
-from expcost import recorderrule, sessions
-from expcost.eligibility import WANTED, sha256
-
-FENCE = "```"
-
-
-class Refused(Exception):
-    """A freeze or a score that does not happen."""
-
-
-def marker():
-    """The one mark that scoring has started; no argument moves it."""
-    return Path.home() / ".local/share/exp-cost-recording/scoring-started"
-
-
-def _walk(private):
-    walk = json.loads((private / "walk.json").read_text())
-    accepted = walk["accepted"]
-    if len(accepted) != WANTED or not all(row["sessions"] for row in accepted):
-        raise Refused(f"walk.json does not list {WANTED} packages with at least one session each")
-    return walk
-
-
-def _copies(private):
-    folder = private / "copies"
-    return {str(path.relative_to(folder)): sha256(path) for path in folder.rglob("*") if path.is_file()}
-
-
-def freeze(private, freeze_file, named):
-    private, freeze_file = Path(private), Path(freeze_file)
-    if marker().exists():
-        raise Refused("scoring has started: there is no second freeze")
-    walk = _walk(private)
-    listed = {name: digest for row in walk["accepted"] for name, digest in row["files"].items()}
-    copies = _copies(private)
-    if copies != listed:
-        raise Refused("the copies are not exactly the files walk.json lists, with the same hashes")
-    frozen = {
-        "walk.json": sha256(private / "walk.json"),
-        "named": {str(path): sha256(path) for path in named},
-        "copies": copies,
-    }
-    freeze_file.write_text(
-        "# Freeze before the recorder verdict (issue 1666, part 02)\n\n"
-        f"{len(frozen['named'])} named files, `walk.json` and {len(copies)} copied session files.\n\n"
-        f"{FENCE}json\n{json.dumps(frozen, indent=1, sort_keys=True)}\n{FENCE}\n"
-    )
-
-
-def _differences(private, frozen):
-    """The names of what no longer matches the freeze."""
-    found = [name for name, digest in frozen["named"].items()
-             if not Path(name).is_file() or sha256(name) != digest]
-    if sha256(private / "walk.json") != frozen["walk.json"]:
-        found.append("walk.json")
-    copies = _copies(private)
-    return found + sorted(name for name in {*copies, *frozen["copies"]} if copies.get(name) != frozen["copies"].get(name))
-
-
-def _row(private, package, session):
-    path = private / "copies" / package / session["project"] / (session["id"] + ".jsonl")
-    try:
-        judged = recorderrule.judge(path)
-    except Exception as error:  # every fault of one session is a fail row; only the type is kept
-        judged = {"result": "fail", "error": type(error).__name__}
-    return {"package": package, **judged, "session": session["id"]}
-
-
-def _table(rows):
-    lines = ["| Package | Session | Result | Model | Sum | New input | Cached read | Cache write | Output |",
-             "|---|---|---|---|---|---|---|---|---|"]
-    for row in rows:
-        head = f"| {row['package']} | {row['session']} | {row['result']} |"
-        for model, figures in sorted(row.get("models", {}).items()):
-            for name in ("F", "R", "T"):
-                counts = " | ".join(str(figures[name][kind]) for kind in sessions.TOKEN_NAMES)
-                lines.append(f"{head} {model} | {name} | {counts} |")
-        if not row.get("models"):
-            lines.append(f"{head} - | - | - | - | - | - |")
-    return lines
-
-
-def _report(verdict, walk, rows, differences):
-    reasons = [
-        f"- {row['package']} {row['session']}: {reason}"
-        for row in rows
-        for reason in [*row.get("reasons", []), *([row["refused"]] if "refused" in row else []),
-                       *([row["error"]] if "error" in row else [])]
-    ]
-    return "\n".join([
-        "# Recorder verdict (issue 1666, part 02)",
-        "",
-        f"**Verdict: {verdict}**",
-        "",
-        "PASS needs 12 packages in which every session passes the frozen rule. A PASS does not show that nothing is "
-        "missing: a reply absent from the saved files is caught only above 3%.",
-        "",
-        "Frozen hashes after scoring: " + ("all still match." if not differences else "DIFFER: " + ", ".join(differences)),
-        "",
-        "## Every package and session",
-        "",
-        "F is the saved-reply sum, R the recorder's sum, T the client's running total.",
-        "",
-        *_table(rows),
-        "",
-        "## Reasons for every fail",
-        "",
-        *(reasons or ["None."]),
-        "",
-        "## Rejected packages",
-        "",
-        "| Package | Reason |",
-        "|---|---|",
-        *[f"| {row['package']} | {row['reason']} |" for row in walk["rejected"]],
-        "",
-    ])
-
-
-def score(private, freeze_file, verdict_file):
-    private, verdict_file = Path(private), Path(verdict_file)
-    if marker().exists():
-        raise Refused("scoring has started: there is no second score")
-    if verdict_file.exists():
-        raise Refused("the verdict file exists")
-    text = Path(freeze_file).read_text()
-    frozen = json.loads(text.split(f"{FENCE}json\n", 1)[1].rsplit(FENCE, 1)[0])
-    differences = _differences(private, frozen)
-    if differences:
-        raise Refused("differs from the freeze: " + ", ".join(differences))
-    walk = _walk(private)
-    marker().parent.mkdir(parents=True, exist_ok=True)
-    with open(marker(), "x") as handle:  # fails when another run got here first
-        handle.write(str(verdict_file) + "\n")
-    rows = [_row(private, row["package"], session) for row in walk["accepted"] for session in row["sessions"]]
-    after = _differences(private, frozen)
-    verdict = "PASS" if not after and all(row["result"] == "pass" for row in rows) else "FAIL"
-    verdict_file.write_text(_report(verdict, walk, rows, after))
-    return {"verdict": verdict, "rows": rows, "hashes_still_match": not after}
-
-
-def main(argv):
-    try:
-        if argv[0] == "freeze":
-            freeze(argv[1], argv[2], argv[3:])
-            print("frozen")
-        elif argv[0] == "score":
-            print("verdict", score(argv[1], argv[2], argv[3])["verdict"])
-        else:
-            raise Refused("first argument is freeze or score")
-    except Refused as error:
-        print(f"refused: {error}")
-        return 2
-    return 0
-
-
-if __name__ == "__main__":
-    sys.exit(main(sys.argv[1:]))
diff --git a/.dev/eval-workspaces/exp-cost-recording/tests/test_verdict.py b/.dev/eval-workspaces/exp-cost-recording/tests/test_verdict.py
deleted file mode 100644
index 531552a83d..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/tests/test_verdict.py
+++ /dev/null
@@ -1,179 +0,0 @@
-"""The freeze over the 12 copied packages and the one scoring of the recorder (issue 1666, part 02)."""
-
-import json
-import shutil
-
-import builders as b
-import pytest
-import test_eligibility as made
-from expcost import eligibility, verdict
-
-
-@pytest.fixture(autouse=True)
-def home(tmp_path, monkeypatch):
-    monkeypatch.setenv("HOME", str(tmp_path / "home"))
-
-
-def walked(tmp_path, private="private", **one):
-    """Twelve made-up packages walked into a private folder; `one` changes the newest of them."""
-    for number in range(1, 12):
-        made.make(tmp_path, number)
-    made.make(tmp_path, 12, **one)
-    folder = tmp_path / private
-    got = eligibility.walk(tmp_path / "done", tmp_path / "projects", folder)
-    assert got["count"] == 12
-    return folder
-
-
-def frozen(tmp_path, private):
-    rules = tmp_path / "rules.md"
-    rules.write_text("rule\n")
-    record = tmp_path / "freeze.md"
-    verdict.freeze(private, record, [rules])
-    return record
-
-
-def scored(tmp_path, private, record, name="verdict.md"):
-    result = verdict.score(private, record, tmp_path / name)
-    assert (tmp_path / name).is_file()
-    return result
-
-
-def a_copy(private):
-    return sorted((private / "copies").rglob("s12.jsonl"))[0]
-
-
-def refroze(private):
-    """Write the walk's hashes again after a test changed a copy, as if the walk had copied that."""
-    walk = json.loads((private / "walk.json").read_text())
-    for row in walk["accepted"]:
-        row["files"] = {name: eligibility.sha256(private / "copies" / name) for name in row["files"]}
-    (private / "walk.json").write_text(json.dumps(walk))
-
-
-def test_all_pass_gives_pass_with_a_helper_file_judged_only_as_part_of_its_session(tmp_path):
-    private = walked(tmp_path, total=(7, 0, 0, 7), helper=made.p.turn("12-h", 5, 4))
-    got = scored(tmp_path, private, frozen(tmp_path, private))
-    assert got["verdict"] == "PASS" and got["hashes_still_match"] is True
-    assert len(got["rows"]) == 12 and [row["result"] for row in got["rows"]] == ["pass"] * 12
-    text = (tmp_path / "verdict.md").read_text()
-    assert "PASS" in text and made.name(12) in text and b.MARKER not in text
-    assert "above 3%" in text
-
-
-def test_a_reply_removed_before_the_walk_gives_fail(tmp_path):
-    private = walked(tmp_path, total=(4, 0, 0, 4))  # the session's replies add up to 3
-    got = scored(tmp_path, private, frozen(tmp_path, private))
-    assert got["verdict"] == "FAIL"
-    assert [row["result"] for row in got["rows"]].count("fail") == 1
-
-
-def test_a_session_without_a_total_gives_fail(tmp_path):
-    private = walked(tmp_path)
-    path = a_copy(private)
-    path.write_text("".join(line for line in path.read_text().splitlines(True) if "cost-state" not in line))
-    refroze(private)
-    got = scored(tmp_path, private, frozen(tmp_path, private))
-    assert got["verdict"] == "FAIL" and "not-checked" in [row["result"] for row in got["rows"]]
-
-
-def test_an_error_while_judging_gives_fail(tmp_path, monkeypatch):
-    private = walked(tmp_path)
-    record = frozen(tmp_path, private)
-
-    def boom(path):
-        raise OSError(b.MARKER)
-
-    monkeypatch.setattr(verdict.recorderrule, "judge", boom)
-    got = scored(tmp_path, private, record)
-    assert got["verdict"] == "FAIL" and got["rows"][0]["error"] == "OSError"
-    assert b.MARKER not in (tmp_path / "verdict.md").read_text()
-
-
-def test_a_hash_that_differs_after_scoring_gives_fail(tmp_path, monkeypatch):
-    private = walked(tmp_path)
-    record = frozen(tmp_path, private)
-    real = verdict.recorderrule.judge
-
-    def and_change(path):
-        (tmp_path / "rules.md").write_text("another\n")
-        return real(path)
-
-    monkeypatch.setattr(verdict.recorderrule, "judge", and_change)
-    got = scored(tmp_path, private, record)
-    assert got["verdict"] == "FAIL" and got["hashes_still_match"] is False
-
-
-def test_a_walk_with_no_session_is_refused(tmp_path):
-    private = walked(tmp_path)
-    walk = json.loads((private / "walk.json").read_text())
-    walk["accepted"][0]["sessions"] = []
-    (private / "walk.json").write_text(json.dumps(walk))
-    with pytest.raises(verdict.Refused):
-        frozen(tmp_path, private)
-
-
-def test_fewer_than_twelve_is_refused(tmp_path):
-    made.make(tmp_path, 1)
-    private = tmp_path / "private"
-    eligibility.walk(tmp_path / "done", tmp_path / "projects", private)
-    with pytest.raises(verdict.Refused):
-        frozen(tmp_path, private)
-
-
-@pytest.mark.parametrize("change", ["named", "copy", "walk", "added", "removed"])
-def test_a_changed_added_or_removed_file_is_refused(tmp_path, change):
-    private = walked(tmp_path)
-    record = frozen(tmp_path, private)
-    if change == "named":
-        (tmp_path / "rules.md").write_text("another\n")
-    elif change == "copy":
-        a_copy(private).write_text("{}\n")
-    elif change == "walk":
-        (private / "walk.json").write_text((private / "walk.json").read_text() + " ")
-    elif change == "added":
-        (a_copy(private).parent / "extra.jsonl").write_text("{}\n")
-    else:
-        a_copy(private).unlink()
-    with pytest.raises(verdict.Refused):
-        verdict.score(private, record, tmp_path / "verdict.md")
-    assert not (tmp_path / "verdict.md").exists() and not verdict.marker().exists()
-
-
-def test_a_second_score_or_freeze_is_refused_whatever_the_folders(tmp_path):
-    private = walked(tmp_path)
-    record = frozen(tmp_path, private)
-    other = tmp_path / "other"
-    shutil.copytree(private, other)
-    second = tmp_path / "freeze-2.md"
-    verdict.freeze(other, second, [])
-    scored(tmp_path, private, record)
-    with pytest.raises(verdict.Refused):
-        verdict.score(other, second, tmp_path / "verdict-2.md")
-    with pytest.raises(verdict.Refused):
-        verdict.freeze(other, tmp_path / "freeze-3.md", [])
-
-
-def test_a_score_after_a_crash_is_refused(tmp_path, monkeypatch):
-    private = walked(tmp_path)
-    record = frozen(tmp_path, private)
-
-    def crash(path):
-        raise KeyboardInterrupt
-
-    monkeypatch.setattr(verdict.recorderrule, "judge", crash)
-    with pytest.raises(KeyboardInterrupt):
-        verdict.score(private, record, tmp_path / "verdict.md")
-    monkeypatch.undo()
-    monkeypatch.setenv("HOME", str(tmp_path / "home"))
-    with pytest.raises(verdict.Refused):
-        verdict.score(private, record, tmp_path / "verdict.md")
-
-
-def test_the_command_runs_both_steps(tmp_path, capsys):
-    private = walked(tmp_path)
-    record, out = tmp_path / "freeze.md", tmp_path / "verdict.md"
-    assert verdict.main(["freeze", str(private), str(record), str(tmp_path / "done" / made.name(1) / "progress.md")]) == 0
-    assert verdict.main(["score", str(private), str(record), str(out)]) == 0
-    assert "PASS" in capsys.readouterr().out
-    assert verdict.main(["score", str(private), str(record), str(out)]) == 2

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py:150 anchor="It writes the verdict file" chk=y,n,n,n family=spent-without-verdict fix=Create the verdict file exclusively before the marker; remove it if the marker cannot be created; test a missing parent folder. first=A1 origin=new: An unwritable verdict path spends the one scoring with no verdict file.
F1.2 sev=blocking trigger=B1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py:67 anchor="if that check fails the verdict is FAIL (R3)" chk=y,n,n,n family=spent-without-verdict fix=Count a missing or unreadable file as a difference; test deleting walk.json while judging. first=A1 origin=new: A file removed during scoring raises instead of giving FAIL.
Saved-probe re-check hit locations (may be empty): 
after: hit lines 39 52 53 56 65 155 161 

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
