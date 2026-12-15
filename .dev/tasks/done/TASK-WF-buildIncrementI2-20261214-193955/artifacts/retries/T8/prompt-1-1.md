0388395a322fb841742d0bdd73011e9732a153be
Review one task for spec compliance.

Task brief: ## Task 8: Define the action journal and its schema

The design needs `apply-journal.tsv` (closed states `intent`, `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed` plus `left-alone`; one row per state change; an `intent` journal row before every call). In `<skill>/data/tsv-schemas.json` remove `apply-journal.tsv` from `not_built` and add its schema with the columns `seq`, `time`, `action id`, `story key`, `kind`, `state`, `observed before`, `desired`, `observed after`, `detail`, and the closed lists for `state` and `kind`; `closeout.JOURNAL_COUNT` in `<skill>/scripts/lib/closeout.py` already reads a `state` column from this file. Add `<skill>/scripts/lib/journal.py`: `append(run, row)` (append-only through `lib/tables.py`, one row at a time), `last_states(run)` (the last state per action id), `open_intents(run)` (action ids whose last row is `intent`) and `final(run, action_id)`. `detail` text that came from GitHub (an error line, a login, a title) goes through `render.untrusted_title`; `observed before`, `desired` and `observed after` keep the real value but may hold no newline or tab.

Tests in `<tests>/test_apply.py` (a new file; later tasks extend it): appending keeps earlier rows byte-equal; `open_intents` returns an action whose last row is `intent` and not one that was settled; a value with a newline is refused; a detail with a bidi control and a backtick comes out neutral; `closeout.board_counts` counts a journal made by the new writer as `tests/skills/test_iteration_plan_return_contract.py` line 430 expects.

Acceptance criteria:
- `apply-journal.tsv` is no longer under `not_built`; `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_tables.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
- A Grep of `<skill>/scripts` shows `lib/journal.py` as the only writer of `apply-journal.tsv`.

AC ids (source order):
T8.AC1: `apply-journal.tsv` is no longer under `not_built`; `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_tables.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
T8.AC2: A Grep of `<skill>/scripts` shows `lib/journal.py` as the only writer of `apply-journal.tsv`.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: 0388395a322fb841742d0bdd73011e9732a153be
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
index 4946895ef..79f4e8b9d 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
@@ -596,9 +596,46 @@
           "not-found"
         ]
       }
+    },
+    "apply-journal.tsv": {
+      "path": "apply-journal.tsv",
+      "columns": [
+        "seq",
+        "time",
+        "action id",
+        "story key",
+        "kind",
+        "state",
+        "observed before",
+        "desired",
+        "observed after",
+        "detail"
+      ],
+      "closed": {
+        "kind": [
+          "board-add",
+          "iteration",
+          "assignee-add",
+          "assignee-remove",
+          "trigger-label",
+          "pipeline",
+          "status",
+          "approved",
+          "blocked-by",
+          "blocked-by-remove"
+        ],
+        "state": [
+          "intent",
+          "verified",
+          "already-correct",
+          "skipped-closed",
+          "restricted",
+          "drift",
+          "failed",
+          "left-alone"
+        ]
+      }
     }
   },
-  "not_built": [
-    "apply-journal.tsv"
-  ]
+  "not_built": []
 }

--- new file src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/journal.py (full contents) ---
"""The action journal `apply-journal.tsv` (design section 11): one row for every state change of every write action, never rewritten.

This module is the only writer of the file. An `intent` row goes in before each call; the row that settles the action follows it
(`verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed` or `left-alone`). A journal that ends on an `intent`
row is an interrupted run: `open_intents` names those actions so `apply` can read them again. Standard library only.
"""

from __future__ import annotations

from datetime import datetime

from . import render, state, tables

NAME = "apply-journal.tsv"
KEYS = ("action id", "story key", "kind", "state")
OPTIONAL = ("observed before", "desired", "observed after", "detail")


def _rows(run: state.Run) -> list[dict]:
    p = run.p(NAME)
    return tables.read(p, NAME) if p.is_file() else []


def append(run: state.Run, row: dict, now: datetime | None = None) -> dict:
    """Add one row at the end and return it as written.

    The caller gives the action id, story key, kind and state, and may give the observed before, desired and observed after values
    and a detail. The row's number and time are set here. The three values keep their real text but may hold no tab or line break
    (`tables.TablesError` otherwise). `detail` may carry text from GitHub (an error line, a login, a title), so it goes through
    `render.untrusted_title`.
    """
    unknown = [k for k in row if k not in KEYS + OPTIONAL]
    if unknown:
        raise tables.TablesError(f"{NAME}: unknown column {unknown[0]}")
    missing = [k for k in KEYS if k not in row]
    if missing:
        raise tables.TablesError(f"{NAME}: column {missing[0]} is missing")
    out = {k: row.get(k, "") for k in KEYS + OPTIONAL}
    out["detail"] = render.untrusted_title(out["detail"])
    out["seq"] = str(len(_rows(run)) + 1)
    out["time"] = state.iso(now or state.utc_now())
    tables.append(run.p(NAME), out, NAME)
    return out


def last_states(run: state.Run) -> dict[str, str]:
    """The last state of each action id, in the order the actions first appear."""
    last: dict[str, str] = {}
    for r in _rows(run):
        last[r["action id"]] = r["state"]
    return last


def open_intents(run: state.Run) -> list[str]:
    """The action ids whose last row is `intent`: a call may have been made and was never settled."""
    return [a for a, s in last_states(run).items() if s == "intent"]


def final(run: state.Run, action_id: str) -> str | None:
    """The settled state of one action, or None when it has no row or its last row is still `intent`."""
    s = last_states(run).get(action_id)
    return None if s in (None, "intent") else s


--- new file tests/skills/iteration_plan/test_apply.py (full contents) ---
"""`apply` (wave 11): the action journal and, in later tasks, the verb itself, its dry run, its preconditions and its rows."""

import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import closeout, journal, state, tables  # noqa: E402

NOW = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)


def row(action="a-1", st="intent", **more):
    return {
        "action id": action,
        "story key": "WEB-1",
        "kind": "board-add",
        "state": st,
        **more,
    }


@pytest.fixture
def run(tmp_path):
    return state.Run(tmp_path)


def test_appending_a_row_keeps_every_earlier_row_byte_equal(run):
    journal.append(run, row("a-1", "intent"), NOW)
    before = run.p("apply-journal.tsv").read_bytes()
    out = journal.append(
        run, row("a-1", "verified", **{"observed after": "item PVTI_1"}), NOW
    )
    after = run.p("apply-journal.tsv").read_bytes()
    assert after.startswith(before) and after != before
    assert out["seq"] == "2" and out["time"] == "2026-12-14T10:00:00Z"
    assert [r["seq"] for r in tables.read(run.p("apply-journal.tsv"))] == ["1", "2"]


def test_an_open_intent_is_an_action_whose_last_row_is_intent_and_not_a_settled_one(
    run,
):
    journal.append(run, row("a-1", "intent"), NOW)
    journal.append(run, row("a-1", "verified"), NOW)
    journal.append(run, row("a-2", "intent"), NOW)
    journal.append(run, row("a-3", "intent"), NOW)
    journal.append(run, row("a-3", "failed", detail="timeout"), NOW)
    assert journal.open_intents(run) == ["a-2"]
    assert journal.last_states(run) == {
        "a-1": "verified",
        "a-2": "intent",
        "a-3": "failed",
    }
    assert journal.final(run, "a-1") == "verified"
    assert journal.final(run, "a-2") is None and journal.final(run, "a-9") is None
    assert journal.open_intents(state.Run(run.path / "nowhere")) == []


def test_a_value_with_a_line_break_or_a_tab_is_refused_and_nothing_is_written(run):
    for column in ("observed before", "desired", "observed after"):
        for bad in ("a\nb", "a\tb", "a\rb"):
            with pytest.raises(tables.TablesError):
                journal.append(run, row(**{column: bad}), NOW)
    assert not run.p("apply-journal.tsv").exists()
    good = journal.append(run, row(desired="Iteration 14 (id it14)"), NOW)
    assert good["desired"] == "Iteration 14 (id it14)"  # the real value stays as it is


def test_a_row_outside_the_closed_lists_or_with_a_wrong_column_is_refused(run):
    for bad in (
        row(st="done"),
        {**row(), "kind": "close-issue"},
        {**row(), "note": "x"},
        {k: v for k, v in row().items() if k != "story key"},
    ):
        with pytest.raises(tables.TablesError):
            journal.append(run, bad, NOW)
    assert not run.p("apply-journal.tsv").exists()


def test_a_detail_from_github_comes_out_neutral(run):
    out = journal.append(
        run,
        row(st="failed", detail="denied ‮gnp.exe `rm -rf` <b>x</b>\nsecond line"),
        NOW,
    )
    d = out["detail"]
    assert "‮" not in d and "`" not in d and "<" not in d and "\n" not in d
    assert tables.read(run.p("apply-journal.tsv"))[0]["detail"] == d


def test_the_board_counts_read_a_journal_made_by_the_writer(run):
    states = (
        ["verified"] * 3
        + ["already-correct"] * 2
        + ["skipped-closed", "restricted", "drift", "failed"]
        + ["left-alone"] * 4
        + ["intent"]
    )
    for i, s in enumerate(states):
        journal.append(run, row(f"a-{i}", s), NOW)
    assert closeout.board_counts(run) == {
        "written": 3,
        "unchanged": 2,
        "closed": 1,
        "restricted": 1,
        "mismatches": 2,
    }


def test_lib_journal_is_the_only_writer_of_the_journal_file():
    named = {
        p.relative_to(SKILL / "scripts").as_posix()
        for p in (SKILL / "scripts").rglob("*.py")
        if "apply-journal" in p.read_text(encoding="utf-8")
    }
    assert named == {"lib/journal.py", "lib/closeout.py"}  # closeout only reads it
    text = (SKILL / "scripts" / "lib" / "closeout.py").read_text(encoding="utf-8")
    assert "write_text" not in text.split("def board_counts")[1].split("\ndef ")[0]



Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `apply-journal.tsv` is named only in lib/closeout.py (a read of the `state` column in `board_counts`, comment at line 33) and in the new lib/journal.py; `tsv-schemas.json` is read by lib/tables.py, whose `schema()` now finds the new entry; the `not_built` key of the schema file is read by no code (Grep of src and tests). tests/skills/test_iteration_plan_return_contract.py writes its own journal with another header (action id, state, note) and still passes. The acceptance run passed (73 tests, artifacts/t8-test.log).
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
