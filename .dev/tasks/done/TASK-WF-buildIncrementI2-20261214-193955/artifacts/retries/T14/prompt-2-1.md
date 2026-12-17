1ec02b4f73cbea9b81cbfd21bd3abe4ee7dddf55
Review one task for spec compliance.

Task brief: ## Task 14: Add `set_approved()` and conditions (a) to (g)

Add to `<skill>/scripts/lib/gh.py` the one function `set_approved(g, ctx)` and the pure function `approved_refusals(ctx)` it calls first. `ctx` is a plain dataclass that `lib/apply.py` builds from reads made just before the write: the authenticated login and the config writer's login and role; the approvals row and the plan hash; the dropped kinds; the story's journal states; the issue payload and its `issue_field_values`; the Project item; the issue's events and the `Date` header of a fresh events read (`Gh.read_with_date`); the open blockers, the state of each `hard` prerequisite and the blocker read status; the repository's approver rule; the story's owner; the `Approved` field and option ids (resolved at wave 0, `lib/intake.py` lines 268 to 280). The function refuses (no write; the row journaled `failed` with `E-ITER-WRITE-FAILED` and the named reason) unless all hold: the account is the writer (`E-ITER-WRITER`) and the writer's person is the approver; an approvals row for the current plan hash exists and does not drop `approved` (`E-ITER-NOT-APPROVED`, `E-ITER-KIND-NOT-APPROVED`); (a) every other row of the story is `verified`, `already-correct` or a `left-alone` row whose `blocks approved` is `no`, read back in this run (a re-read row journaled `drift` fails it); (b) at least one whole second has passed since the trigger label's latest `labeled` event on GitHub's clock, measured by the `Date` header of a fresh events read (`apply` waits for the next whole second, bounded, and refuses on timeout); (c) the issue is not already approved, read just before the write, and an unreadable approval counts as approved; (d) the repository's approver rule is `yes` and the story's owner is not the writer; (e) the kind is on in the config and not dropped by the approval line; (f) no open blocker, no open `hard` prerequisite and a blocker read that did not fail; (g) the assignee set read back just before the write is exactly the owner's login. On success it makes the one call `Gh.write("approved", ...)` and the caller reads the value back from `issue_field_values`. The row `requires` every other row of its story.

Create `<tests>/test_approved_guard.py` (design section 14). Static scan of every file under `<skill>` (scripts, templates, refs, data, SKILL.md): the text of an `issue-field-values` write may appear only at three named sites: the `approved` entry of the `write_calls` table in `data/release-pieces.json` (found by its JSON key path), the validator lookup of that entry in `Gh.write`, and `set_approved()` (found by AST function name in `lib/gh.py`); a permit-table row or a validator pattern is told from a write by those exact sites, so a second entry in the table, a second function with the text, or the text in a ref, a template or `SKILL.md` fails; and every other argument list that names the field `Approved` is a read (as `tests/skills/test_issue_prepare.py` lines 257 to 260 scan). Planted negatives, each its own case: a second `issue-field-values` write added to a copy of a script, of a template, of a ref and of `data/release-pieces.json` (under another key) each fails the scan. `Gh.write("approved", ...)` called from any function other than `set_approved` raises.

Paired negatives, each beside the passing story and each refusing with `FakeGh.write_calls()` empty: an authenticated account other than the writer, a writer whose person is not the approver, no approvals row, an approval line that drops `approved`, a stale plan hash, a story with a `left-alone` row that blocks `Approved`; condition (a) with a failed earlier row and with a `drift` re-read row; (b) with a `Date` header in the same second as the label event; (c) with an approved issue and with an unreadable approval; (d) with an approver rule `no`, with `unknown`, and with the owner equal to the writer; (e) with the kind switched off in the config and with the kind dropped by the approval line; (f) with an open blocker, with an open `hard` prerequisite and with a failed blocker read; (g) with a co-assignee and with nobody assigned.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_approved_guard.py <tests>/test_gh.py -q` passes with every negative refusing and no write call for it; the passing case makes exactly one write call and reads back `Yes`.
- The four planted-negative scan cases fail the scan as intended.
- `<nolive> uv run pytest <tests>/test_untrusted_sites.py tests/skills/test_worker_contract.py -q` passes.

Depends on: Task 12

AC ids (source order):
T14.AC1: `<nolive> uv run pytest <tests>/test_approved_guard.py <tests>/test_gh.py -q` passes with every negative refusing and no write call for it; the passing case makes exactly one write call and reads back `Yes`.
T14.AC2: The four planted-negative scan cases fail the scan as intended.
T14.AC3: `<nolive> uv run pytest <tests>/test_untrusted_sites.py tests/skills/test_worker_contract.py -q` passes.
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
Start sha: 1ec02b4f73cbea9b81cbfd21bd3abe4ee7dddf55
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
index fab4aa439..2bbce76b9 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
@@ -14,8 +14,10 @@ import os
 import re
 import shutil
 import subprocess
+import sys
 import time
-from dataclasses import dataclass
+from dataclasses import dataclass, field, replace
+from datetime import datetime
 from email.utils import parsedate_to_datetime
 from pathlib import Path
 
@@ -93,6 +95,7 @@ class Gh:
         self.project = cfg["project_number"]
         self.project_id = None  # the id `apply` resolved live for that organization and number (set_project_id)
         self.trigger_label = (cfg.get("release") or {}).get("trigger_label")
+        self.approved_option = (cfg.get("release") or {}).get("approved_option")
         self.repos = {r["key"]: r["repo"] for r in cfg["repositories"]}
         self.transport = transport if transport is not None else default_transport()
         self.tries = tries
@@ -550,6 +553,32 @@ class Gh:
                 f"{call_name!r} is not one of the closed writes",
                 4,
             )
+        if (
+            call_name == "approved"
+        ):  # the one write that starts agents: only set_approved() may make it, with its one body
+            if sys._getframe(1).f_code is not set_approved.__code__:
+                raise GhError(
+                    "E-ITER-REPO-REFUSED",
+                    "the Approved write is made by set_approved() and by nothing else",
+                    4,
+                )
+            try:
+                items = json.loads(input_text or "")["issue_field_values"]
+            except (ValueError, KeyError, TypeError):
+                items = None
+            if (
+                not isinstance(items, list)
+                or len(items) != 1
+                or not isinstance(items[0], dict)
+                or set(items[0]) != {"field_id", "value"}
+                or items[0]["value"] != self.approved_option
+                or not self.approved_option
+            ):
+                raise GhError(
+                    "E-ITER-REPO-REFUSED",
+                    "the Approved write sets the one configured Approved option and nothing else",
+                    4,
+                )
         if "path" in entry:
             if input_text is None or tmp_dir is None:
                 raise GhError(
@@ -586,3 +615,160 @@ class Gh:
         except Exception as exc:  # a transport that raises is a failed write: the caller reads the value again
             return Result(125, "", exc.__class__.__name__)
         return Result(res.rc, scrub(res.out), scrub(res.err))
+
+
+# ---------------------------------------------------------------- the Approved write and its guard (design section 11.1 and 11.2)
+@dataclass
+class ApprovedCtx:
+    """What the guard reads, all of it made by reads just before the call: `apply` builds it, this module only judges it."""
+
+    login: str  # the authenticated account
+    writer_login: str  # the config's writer
+    writer_role: str  # the role of the writer's person: it must be `approver`
+    writer_person: str
+    owner_person: str  # the story's owner
+    owner_login: str
+    plan_hash: str  # the plan hash now
+    approval: dict | None  # the row of approvals.tsv the run writes under
+    kind_on: bool  # the config switches the kind on
+    story_rows: list = field(
+        default_factory=list
+    )  # the story's other plan rows (action id, kind, blocks approved)
+    states: dict = field(
+        default_factory=dict
+    )  # action id -> the last journal state of this run
+    approved_value: str = (
+        "unknown"  # the issue's Approved value read now: empty, a value, or `unknown`
+    )
+    label_time: datetime | None = (
+        None  # the latest `labeled` event of the trigger label, GitHub's clock
+    )
+    clock: datetime | None = (
+        None  # the Date header of the fresh events read, GitHub's clock
+    )
+    approver_rule: str = ""
+    open_blockers: list = field(default_factory=list)
+    hard_prereqs: list = field(default_factory=list)  # "KEY:open" or "KEY:closed"
+    blocker_read: str = "unknown"
+    assignees: list = field(
+        default_factory=list
+    )  # the logins read just before the call
+    repo: str = ""
+    number: int = 0
+    field_id: str = ""
+
+
+def approved_refusals(ctx: ApprovedCtx) -> list:
+    """Every reason the Approved write must not be made, as (error code, reason) in the order of the guard; an empty list means every condition holds.
+
+    The account and the approval come first (E-ITER-WRITER, E-ITER-NOT-APPROVED, E-ITER-KIND-NOT-APPROVED), then conditions (a) to (g)
+    of design section 11.1 (E-ITER-WRITE-FAILED). Pure: it reads nothing and writes nothing."""
+    out = []
+    if (ctx.login or "").lower() != (ctx.writer_login or "").lower():
+        out.append(
+            ("E-ITER-WRITER", "the authenticated account is not the configured writer")
+        )
+    if ctx.writer_role != "approver":
+        out.append(("E-ITER-WRITER", "the writer's person is not the approver"))
+    if ctx.approval is None:
+        out.append(("E-ITER-NOT-APPROVED", "no approval is recorded for this run"))
+    elif ctx.approval.get("plan_hash") != ctx.plan_hash:
+        out.append(
+            ("E-ITER-NOT-APPROVED", "the approval was given for another plan hash")
+        )
+    elif "approved" in (ctx.approval.get("without") or "").split(","):
+        out.append(
+            ("E-ITER-KIND-NOT-APPROVED", "the approval line drops the approved kind")
+        )
+    for row in ctx.story_rows:  # (a)
+        st = ctx.states.get(row["action id"])
+        if st in ("verified", "already-correct"):
+            continue
+        if st == "left-alone" and row.get("blocks approved") == "no":
+            continue
+        out.append(
+            (
+                "E-ITER-WRITE-FAILED",
+                f"(a) the {row['kind']} row is {st or 'not run'}, not verified, already correct or a left-alone row that does not block",
+            )
+        )
+    if ctx.label_time is None or ctx.clock is None:  # (b)
+        out.append(
+            (
+                "E-ITER-WRITE-FAILED",
+                "(b) the time of the trigger label's event or GitHub's clock is not known",
+            )
+        )
+    elif int(ctx.clock.timestamp()) - int(ctx.label_time.timestamp()) < 1:
+        out.append(
+            (
+                "E-ITER-WRITE-FAILED",
+                "(b) less than a whole second has passed since the trigger label was added",
+            )
+        )
+    if ctx.approved_value != "":  # (c)
+        out.append(
+            (
+                "E-ITER-WRITE-FAILED",
+                "(c) the approval of the issue cannot be read, so it counts as approved"
+                if ctx.approved_value == "unknown"
+                else "(c) the issue is already approved",
+            )
+        )
+    if ctx.approver_rule != "yes":  # (d)
+        out.append(
+            (
+                "E-ITER-WRITE-FAILED",
+                f"(d) the repository's approver rule is {ctx.approver_rule or 'unknown'}",
+            )
+        )
+    if ctx.owner_person == ctx.writer_person:
+        out.append(
+            (
+                "E-ITER-WRITE-FAILED",
+                "(d) the story's owner is the writer, who cannot approve their own story",
+            )
+        )
+    if not ctx.kind_on:  # (e)
+        out.append(
+            ("E-ITER-WRITE-FAILED", "(e) the config switches the approved kind off")
+        )
+    opens = [x for x in ctx.hard_prereqs if x.endswith(":open")]  # (f)
+    if ctx.open_blockers:
+        out.append(("E-ITER-WRITE-FAILED", "(f) the issue has an open blocker"))
+    if opens:
+        out.append(
+            (
+                "E-ITER-WRITE-FAILED",
+                f"(f) a hard prerequisite is open: {opens[0].split(':')[0]}",
+            )
+        )
+    if ctx.blocker_read != "ok":
+        out.append(("E-ITER-WRITE-FAILED", "(f) the blocker read did not succeed"))
+    if sorted(a.lower() for a in ctx.assignees) != [ctx.owner_login.lower()]:  # (g)
+        out.append(
+            (
+                "E-ITER-WRITE-FAILED",
+                "(g) the assignees are not exactly the story's owner",
+            )
+        )
+    return out
+
+
+def set_approved(g: Gh, ctx: ApprovedCtx, tmp_dir) -> Result:
+    """The skill's only Approved mutation: one POST to issue-field-values, made after the account is read again and every condition holds.
+
+    A refused write raises GhError (the caller journals the row `failed` with its code and reason) and no call is made. On success the
+    transport's Result comes back and the caller reads the value from the issue again."""
+    ctx = replace(ctx, login=g.login())
+    refusals = approved_refusals(ctx)
+    if refusals:
+        code, reason = refusals[0]
+        raise GhError(code, reason, 4 if code != "E-ITER-WRITE-FAILED" else 1)
+    body = {
+        "issue_field_values": [{"field_id": ctx.field_id, "value": g.approved_option}]
+    }
+    args, text = g.build_write(
+        "approved", repo=ctx.repo, number=ctx.number, body=body, tmp_dir=tmp_dir
+    )
+    return g.write("approved", args, text, tmp_dir)
diff --git a/tests/skills/iteration_plan/test_gh.py b/tests/skills/iteration_plan/test_gh.py
index 966fcc034..abed6084a 100644
--- a/tests/skills/iteration_plan/test_gh.py
+++ b/tests/skills/iteration_plan/test_gh.py
@@ -258,7 +258,6 @@ def test_each_write_call_is_accepted_in_exactly_its_one_form(team_config, tmp_pa
         do(g, "assignee-remove", body={"assignees": ["max-sample"]}, **body()).rc == 0
     )
     assert do(g, "trigger-label", body={"labels": [LABEL]}, **body()).rc == 0
-    assert do(g, "approved", body={"issue_field_values": []}, **body()).rc == 0
     calls = fake.calls
     assert calls[0] == [
         "project",
@@ -275,13 +274,15 @@ def test_each_write_call_is_accepted_in_exactly_its_one_form(team_config, tmp_pa
     ]
     assert calls[2][-2:] == ["--single-select-option-id", "opt1"]
     paths = [(c[2], c[3]) for c in calls[3:]]
-    assert paths == [
-        ("POST", f"repos/{WEB}/issues/12/assignees"),
-        ("DELETE", f"repos/{WEB}/issues/12/assignees"),
-        ("POST", f"repos/{WEB}/issues/12/labels"),
-        ("POST", f"repos/{WEB}/issues/12/issue-field-values"),
-    ]
-    assert len(fake.write_calls()) == 7  # one transport call for each write, no retry
+    assert (
+        paths
+        == [
+            ("POST", f"repos/{WEB}/issues/12/assignees"),
+            ("DELETE", f"repos/{WEB}/issues/12/assignees"),
+            ("POST", f"repos/{WEB}/issues/12/labels"),
+        ]
+    )  # the Approved write is made only through set_approved(): tests/skills/iteration_plan/test_approved_guard.py
+    assert len(fake.write_calls()) == 6  # one transport call for each write, no retry
     assert all(c[0] == "api" and c[4] == "--input" for c in calls[3:])
     for c in calls[3:]:
         f = (tmp_path / c[5].split("/")[-1]).resolve()
@@ -512,7 +513,7 @@ def test_the_date_of_an_events_read_comes_from_the_response_header(team_config):
 WRITE_TEXT = re.compile(
     r"\b(POST|PATCH|PUT|DELETE)\b|set_approved|addProjectV2|updateProjectV2|createIssue|updateIssue|setIssueField|IssueFieldValue"
 )
-WRITE_FUNCTIONS = {"write"}  # `set_approved` joins it in Task 14
+WRITE_FUNCTIONS = {"write", "set_approved"}
 
 
 def test_gh_py_holds_write_text_only_in_the_write_functions():

--- new file tests/skills/iteration_plan/test_approved_guard.py (full contents) ---
"""The Approved write (design sections 11.1, 11.2 and 14): one function holds it, it is guarded, and a static scan keeps it the only one.

`Approved` starts agents on a watched repository. Every negative below refuses with no write call, beside the passing story."""

import ast
import json
import re
import shutil
from datetime import datetime, timezone

import pytest
from lib import gh
from lib import live as livemod

from .conftest import SKILL, FakeGh, ok

WEB = "sample-org/web"
APPROVED_YES = [
    {"issue_field_name": "Approved", "single_select_option": {"name": "Yes"}}
]
TEXT = "issue-field-values"
SCRIPTS = SKILL / "scripts"


# ---------------------------------------------------------------- the static scan
def _sites(source: str) -> list:
    """(first line, last line) of the two functions that may hold the text: `Gh.write` (a method of class Gh) and the module-level set_approved."""
    tree = ast.parse(source)
    out = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == "set_approved":
            out.append((node.lineno, node.end_lineno))
        if isinstance(node, ast.ClassDef) and node.name == "Gh":
            out += [
                (m.lineno, m.end_lineno)
                for m in node.body
                if isinstance(m, ast.FunctionDef) and m.name == "write"
            ]
    return out


def _json_hits(node, path=()):
    if isinstance(node, str):
        if TEXT in node:
            yield path
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from _json_hits(v, path + (k,))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _json_hits(v, path + (i,))


def scan(root) -> list:
    """Every place under the skill folder where the text of an issue-field-values write stands outside its three named sites:
    the `approved` entry of `write_calls` in data/release-pieces.json (by its key path), `Gh.write` and `set_approved()` in lib/gh.py."""
    found = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if TEXT not in text:
            continue
        rel = p.relative_to(root).as_posix()
        if rel == "data/release-pieces.json":
            for path in _json_hits(json.loads(text)):
                if path != ("write_calls", "approved", "path"):
                    found.append((rel, "/".join(map(str, path))))
        elif rel == "scripts/lib/gh.py":
            sites = _sites(text)
            for n, ln in enumerate(text.splitlines(), 1):
                if TEXT in ln and not any(a <= n <= b for a, b in sites):
                    found.append((rel, f"line {n}"))
        else:
            found.append((rel, "the text of the write"))
    return found


WRITE_LINE = re.compile(r"-X|--input|POST|PATCH|PUT|DELETE|\.post\(|\.put\(")


WRITE_WORDS = {"-X", "--input", "--method", "POST", "PATCH", "PUT", "DELETE"}


def approved_arguments(root) -> list:
    """Argument lists of the scripts that name the field `Approved` beside a write marker (a method flag, an input flag or a write verb):
    every other argument list that names it is a read. Each list or tuple literal and each call is judged whole, however it is laid out."""
    out = []
    for p in sorted((root / "scripts").rglob("*.py")):
        tree = ast.parse(p.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, (ast.List, ast.Tuple)):
                items = node.elts
            elif isinstance(node, ast.Call):
                items = [*node.args, *(k.value for k in node.keywords)]
            else:
                continue
            words = {
                i.value
                for i in items
                if isinstance(i, ast.Constant) and isinstance(i.value, str)
            }
            if "Approved" in words and words & WRITE_WORDS:
                out.append((p.relative_to(root).as_posix(), node.lineno))
    return out


def test_the_text_of_the_write_stands_at_its_three_named_sites_and_nowhere_else():
    assert scan(SKILL) == []
    table = json.loads((SKILL / "data" / "release-pieces.json").read_text())
    assert list(_json_hits(table)) == [("write_calls", "approved", "path")]
    gh_text = (SKILL / "scripts" / "lib" / "gh.py").read_text()
    assert TEXT in gh_text  # set_approved() names it in its own text
    assert approved_arguments(SKILL) == []


@pytest.fixture
def copy_of_skill(tmp_path):
    dest = tmp_path / "skill"
    shutil.copytree(SKILL, dest, ignore=shutil.ignore_patterns("__pycache__"))
    return dest


PLANT = f"gh api -X POST repos/o/r/issues/1/{TEXT} --input x.json"


@pytest.mark.parametrize(
    "rel",
    [
        "scripts/lib/render.py",  # a second write in a script
        "templates/build/status.md",  # in a template
        "refs/approve.md",  # in a ref
        "SKILL.md",  # in the router
    ],
)
def test_a_second_write_planted_in_a_script_a_template_a_ref_or_the_router_fails_the_scan(
    copy_of_skill, rel
):
    p = copy_of_skill / rel
    p.write_text(p.read_text() + "\n" + PLANT + "\n")
    assert scan(copy_of_skill) == [(rel, "the text of the write")]


def test_a_second_entry_planted_in_the_release_table_fails_the_scan(copy_of_skill):
    p = copy_of_skill / "data" / "release-pieces.json"
    data = json.loads(p.read_text())
    data["write_calls"]["approved-again"] = dict(data["write_calls"]["approved"])
    p.write_text(json.dumps(data))
    assert scan(copy_of_skill) == [
        ("data/release-pieces.json", "write_calls/approved-again/path")
    ]


def test_a_second_function_of_gh_py_holding_the_text_fails_the_scan(copy_of_skill):
    p = copy_of_skill / "scripts" / "lib" / "gh.py"
    p.write_text(
        p.read_text() + f'\n\ndef second():\n    return "repos/o/r/issues/1/{TEXT}"\n'
    )
    found = scan(copy_of_skill)
    assert len(found) == 1 and found[0][0] == "scripts/lib/gh.py"


def test_an_argument_list_that_writes_the_approved_field_outside_the_sites_fails_the_scan(
    copy_of_skill,
):
    p = copy_of_skill / "scripts" / "lib" / "render.py"
    before = len(p.read_text().splitlines())
    p.write_text(
        p.read_text()
        + '\nARGS = [\n    "api",\n    "-X",\n    "POST",\n    "repos/o/r/x",\n    "--field",\n    "Approved",\n]\n'
    )
    assert approved_arguments(copy_of_skill) == [("scripts/lib/render.py", before + 2)]
    p.write_text(
        p.read_text()
        + '\nread_it(["api", "repos/o/r/issues/1", "--jq", "Approved"], "Approved")\n'
    )
    assert (
        len(approved_arguments(copy_of_skill)) == 1
    )  # a read that names the field is not a write


# ---------------------------------------------------------------- Gh.write("approved") is reachable from set_approved only
def clock(second):
    return datetime(2026, 12, 14, 10, 0, second, tzinfo=timezone.utc)


def make_fake(login="kim-sample"):
    fake = FakeGh()
    fake.on(lambda a: a[:2] == ["api", "user"], ok(login + "\n"))
    fake.on(
        lambda a: "-X" in a,
        ok(json.dumps({"number": 12, "issue_field_values": APPROVED_YES})),
    )
    fake.on(  # the issue reads Approved only once a write call has been made
        lambda a: (
            a[:2] == ["api", f"repos/{WEB}/issues/12"] and bool(fake.write_calls())
        ),
        ok(json.dumps({"number": 12, "issue_field_values": APPROVED_YES})),
    )
    fake.on(
        lambda a: a[:2] == ["api", f"repos/{WEB}/issues/12"],
        ok(json.dumps({"number": 12, "issue_field_values": []})),
    )
    return fake


def bound(team_config, fake):
    return gh.Gh(team_config, transport=fake, sleep=lambda s: None)


def good(**changes):
    """A context in which every condition holds: the story's other rows are written, the label is two seconds old, nothing blocks."""
    rows = [
        {"action id": "a-1", "kind": "trigger-label", "blocks approved": ""},
        {"action id": "a-2", "kind": "pipeline", "blocks approved": ""},
        {"action id": "a-3", "kind": "iteration", "blocks approved": "no"},
    ]
    base = dict(
        login="kim-sample",
        writer_login="kim-sample",
        writer_role="approver",
        writer_person="kim",
        owner_person="lou",
        owner_login="lou-sample",
        plan_hash="H1",
        approval={"id": "A1", "plan_hash": "H1", "without": "", "line": "approve"},
        kind_on=True,
        story_rows=rows,
        states={"a-1": "verified", "a-2": "already-correct", "a-3": "left-alone"},
        approved_value="",
        label_time=clock(1),
        clock=clock(3),
        approver_rule="yes",
        open_blockers=[],
        hard_prereqs=["WEB-3:closed"],
        blocker_read="ok",
        assignees=["lou-sample"],
        repo=WEB,
        number=12,
        field_id="FIELD_1",
    )
    base.update(changes)
    return gh.ApprovedCtx(**base)


def test_a_write_of_approved_from_anywhere_but_set_approved_raises_and_makes_no_call(
    team_config, tmp_path
):
    fake = make_fake()
    g = bound(team_config, fake)
    body = {"issue_field_values": [{"field_id": "FIELD_1", "value": "Yes"}]}
    args, text = g.build_write(
        "approved", repo=WEB, number=12, body=body, tmp_dir=tmp_path
    )
    with pytest.raises(gh.GhError) as ei:
        g.write("approved", args, text, tmp_path)
    assert ei.value.code == "E-ITER-REPO-REFUSED" and "set_approved" in ei.value.message
    assert fake.write_calls() == []


def test_the_passing_story_makes_exactly_one_write_call_and_reads_back_yes(
    team_config, tmp_path
):
    fake = make_fake()
    g = bound(team_config, fake)
    before = g.api_json(f"repos/{WEB}/issues/12")
    assert (
        livemod.approved_value(before, "Approved") == ""
    )  # nothing is approved until the write
    res = gh.set_approved(g, good(), tmp_path)
    assert res.rc == 0
    calls = fake.write_calls()
    assert len(calls) == 1
    assert calls[0][:4] == ["api", "-X", "POST", f"repos/{WEB}/issues/12/{TEXT}"]
    sent = json.loads((tmp_path / calls[0][5].split("/")[-1]).read_text())
    assert sent == {"issue_field_values": [{"field_id": "FIELD_1", "value": "Yes"}]}
    after = g.api_json(f"repos/{WEB}/issues/12")
    assert livemod.approved_value(after, "Approved") == "Yes"
    assert gh.approved_refusals(good()) == []


def test_the_write_sets_the_one_configured_option_and_nothing_else(
    team_config, tmp_path
):
    fake = make_fake()
    g = bound(team_config, fake)
    real = g.build_write
    for bad in (
        {"issue_field_values": []},
        {"issue_field_values": [{"field_id": "F", "value": "No"}]},
        {
            "issue_field_values": [
                {"field_id": "F", "value": "Yes"},
                {"field_id": "G", "value": "Yes"},
            ]
        },
        {"issue_field_values": [{"field_id": "F", "value": "Yes", "extra": 1}]},
        {"labels": ["x"]},
    ):
        g.build_write = lambda call, bad=bad, **kw: real(call, **{**kw, "body": bad})
        with (
            pytest.raises(gh.GhError) as ei
        ):  # the call is made from set_approved itself: only the body check can refuse it
            gh.set_approved(g, good(), tmp_path)
        assert "one configured Approved option" in ei.value.message
    assert fake.write_calls() == []


# ---------------------------------------------------------------- each condition refuses, beside the passing story
def refuses(team_config, tmp_path, code, **changes):
    fake = make_fake(changes.pop("account", "kim-sample"))
    g = bound(team_config, fake)
    with pytest.raises(gh.GhError) as ei:
        gh.set_approved(g, good(**changes), tmp_path)
    assert ei.value.code == code, ei.value.message
    assert fake.write_calls() == []
    return ei.value


def test_an_authenticated_account_other_than_the_writer_is_refused(
    team_config, tmp_path
):
    refuses(team_config, tmp_path, "E-ITER-WRITER", account="someone-else")


def test_a_writer_whose_person_is_not_the_approver_is_refused(team_config, tmp_path):
    refuses(team_config, tmp_path, "E-ITER-WRITER", writer_role="member")


def test_no_approvals_row_is_refused(team_config, tmp_path):
    refuses(team_config, tmp_path, "E-ITER-NOT-APPROVED", approval=None)


def test_a_stale_plan_hash_is_refused(team_config, tmp_path):
    refuses(team_config, tmp_path, "E-ITER-NOT-APPROVED", plan_hash="H2")


def test_an_approval_line_that_drops_approved_is_refused(team_config, tmp_path):
    refuses(
        team_config,
        tmp_path,
        "E-ITER-KIND-NOT-APPROVED",
        approval={"id": "A1", "plan_hash": "H1", "without": "status,approved"},
    )


def test_a_story_with_a_left_alone_row_that_blocks_approved_is_refused(
    team_config, tmp_path
):
    rows = [{"action id": "a-1", "kind": "assignee-add", "blocks approved": "yes"}]
    refuses(
        team_config,
        tmp_path,
        "E-ITER-WRITE-FAILED",
        story_rows=rows,
        states={"a-1": "left-alone"},
    )


def test_condition_a_an_earlier_row_that_failed_or_drifted_or_was_not_run_is_refused(
    team_config, tmp_path
):
    for st in ("failed", "drift", "restricted", "skipped-closed", "intent", None):
        states = {"a-1": "verified", "a-2": st, "a-3": "left-alone"}
        err = refuses(team_config, tmp_path, "E-ITER-WRITE-FAILED", states=states)
        assert err.message.startswith("(a)")


def test_condition_b_a_label_in_the_same_second_as_the_clock_is_refused_and_the_next_second_passes(
    team_config, tmp_path
):
    err = refuses(
        team_config,
        tmp_path,
        "E-ITER-WRITE-FAILED",
        label_time=clock(3),
        clock=clock(3),
    )
    assert err.message.startswith("(b)")
    assert (
        gh.approved_refusals(good(label_time=clock(3), clock=clock(4))) == []
    )  # a whole second later
    refuses(team_config, tmp_path, "E-ITER-WRITE-FAILED", label_time=None)
    refuses(team_config, tmp_path, "E-ITER-WRITE-FAILED", clock=None)


def test_condition_c_an_approved_issue_and_an_unreadable_approval_are_refused(
    team_config, tmp_path
):
    assert refuses(
        team_config, tmp_path, "E-ITER-WRITE-FAILED", approved_value="Yes"
    ).message.startswith("(c)")
    assert (
        "cannot be read"
        in refuses(
            team_config, tmp_path, "E-ITER-WRITE-FAILED", approved_value="unknown"
        ).message
    )


@pytest.mark.parametrize("rule", ["no", "unknown", ""])
def test_condition_d_an_approver_rule_that_is_not_yes_is_refused(
    team_config, tmp_path, rule
):
    assert refuses(
        team_config, tmp_path, "E-ITER-WRITE-FAILED", approver_rule=rule
    ).message.startswith("(d)")


def test_condition_d_a_story_the_writer_owns_is_refused(team_config, tmp_path):
    assert (
        "owner is the writer"
        in refuses(
            team_config, tmp_path, "E-ITER-WRITE-FAILED", owner_person="kim"
        ).message
    )


def test_condition_e_a_kind_switched_off_in_the_config_is_refused(
    team_config, tmp_path
):
    assert refuses(
        team_config, tmp_path, "E-ITER-WRITE-FAILED", kind_on=False
    ).message.startswith("(e)")


def test_condition_f_an_open_blocker_an_open_prerequisite_and_a_failed_blocker_read_are_refused(
    team_config, tmp_path
):
    for change in (
        {"open_blockers": ["WEB-9"]},
        {"hard_prereqs": ["WEB-3:open"]},
        {"blocker_read": "unknown"},
    ):
        assert refuses(
            team_config, tmp_path, "E-ITER-WRITE-FAILED", **change
        ).message.startswith("(f)")


def test_condition_g_a_co_assignee_and_nobody_assigned_are_refused(
    team_config, tmp_path
):
    for logins in (["lou-sample", "max-sample"], [], ["max-sample"]):
        assert refuses(
            team_config, tmp_path, "E-ITER-WRITE-FAILED", assignees=logins
        ).message.startswith("(g)")


def test_the_account_is_read_again_just_before_the_write(team_config, tmp_path):
    fake = make_fake("kim-sample")
    g = bound(team_config, fake)
    gh.set_approved(
        g, good(login="someone-else"), tmp_path
    )  # the context's login is replaced by the fresh read
    assert [c[:2] for c in fake.calls][0] == ["api", "user"]
    assert len(fake.write_calls()) == 1


def test_approved_refusals_lists_every_failed_condition_in_the_guard_order():
    codes = [
        c
        for c, _ in gh.approved_refusals(
            good(login="x", approval=None, approved_value="Yes", assignees=[])
        )
    ]
    assert codes == [
        "E-ITER-WRITER",
        "E-ITER-NOT-APPROVED",
        "E-ITER-WRITE-FAILED",
        "E-ITER-WRITE-FAILED",
    ]


def test_a_function_named_write_in_another_class_does_not_pass_as_the_site(
    copy_of_skill,
):
    p = copy_of_skill / "scripts" / "lib" / "gh.py"
    p.write_text(
        p.read_text()
        + f'\n\nclass Other:\n    def write(self):\n        return "repos/o/r/issues/1/{TEXT}"\n'
    )
    found = scan(copy_of_skill)
    assert len(found) == 1 and found[0][0] == "scripts/lib/gh.py"



Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the fix pass saved the AC3 run as artifacts/t14-ac3.log (test_untrusted_sites.py and test_worker_contract.py: 1277 passed) and changed only test_approved_guard.py: the scan now judges each argument list whole (AST) and allows the text only in the `write` method of class Gh and the module-level set_approved; the fake issue reads Approved only after a write call. The medium and note findings of the first review are recorded (the field id is not compared in the body check because the design sends the option name; set_approved takes the run's tmp folder as a third argument, which Task 15 passes). Gh.login reads `api user` each call (no cache). Task 15 owns the bounded wait for the next whole second in condition (b). Acceptance run: artifacts/t14-test.log.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_plan/test_approved_guard.py b/tests/skills/iteration_plan/test_approved_guard.py
index 417b9b31a..bd0f12c88 100644
--- a/tests/skills/iteration_plan/test_approved_guard.py
+++ b/tests/skills/iteration_plan/test_approved_guard.py
@@ -23,13 +23,20 @@ SCRIPTS = SKILL / "scripts"
 
 
 # ---------------------------------------------------------------- the static scan
-def _functions(source: str) -> list:
-    """(name, first line, last line) of every function of a module, nested ones included."""
-    return [
-        (n.name, n.lineno, n.end_lineno)
-        for n in ast.walk(ast.parse(source))
-        if isinstance(n, ast.FunctionDef)
-    ]
+def _sites(source: str) -> list:
+    """(first line, last line) of the two functions that may hold the text: `Gh.write` (a method of class Gh) and the module-level set_approved."""
+    tree = ast.parse(source)
+    out = []
+    for node in tree.body:
+        if isinstance(node, ast.FunctionDef) and node.name == "set_approved":
+            out.append((node.lineno, node.end_lineno))
+        if isinstance(node, ast.ClassDef) and node.name == "Gh":
+            out += [
+                (m.lineno, m.end_lineno)
+                for m in node.body
+                if isinstance(m, ast.FunctionDef) and m.name == "write"
+            ]
+    return out
 
 
 def _json_hits(node, path=()):
@@ -60,16 +67,10 @@ def scan(root) -> list:
                 if path != ("write_calls", "approved", "path"):
                     found.append((rel, "/".join(map(str, path))))
         elif rel == "scripts/lib/gh.py":
-            funcs = _functions(text)
+            sites = _sites(text)
             for n, ln in enumerate(text.splitlines(), 1):
-                if TEXT in ln:
-                    inside = [
-                        f
-                        for f in funcs
-                        if f[1] <= n <= f[2] and f[0] in ("write", "set_approved")
-                    ]
-                    if not inside:
-                        found.append((rel, f"line {n}"))
+                if TEXT in ln and not any(a <= n <= b for a, b in sites):
+                    found.append((rel, f"line {n}"))
         else:
             found.append((rel, "the text of the write"))
     return found
@@ -78,13 +79,29 @@ def scan(root) -> list:
 WRITE_LINE = re.compile(r"-X|--input|POST|PATCH|PUT|DELETE|\.post\(|\.put\(")
 
 
+WRITE_WORDS = {"-X", "--input", "--method", "POST", "PATCH", "PUT", "DELETE"}
+
+
 def approved_arguments(root) -> list:
-    """Lines of the scripts that name the field `Approved` beside a write marker: every other argument list that names it is a read."""
+    """Argument lists of the scripts that name the field `Approved` beside a write marker (a method flag, an input flag or a write verb):
+    every other argument list that names it is a read. Each list or tuple literal and each call is judged whole, however it is laid out."""
     out = []
     for p in sorted((root / "scripts").rglob("*.py")):
-        for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
-            if re.search(r"""["']Approved["']""", ln) and WRITE_LINE.search(ln):
-                out.append((p.relative_to(root).as_posix(), n))
+        tree = ast.parse(p.read_text(encoding="utf-8"))
+        for node in ast.walk(tree):
+            if isinstance(node, (ast.List, ast.Tuple)):
+                items = node.elts
+            elif isinstance(node, ast.Call):
+                items = [*node.args, *(k.value for k in node.keywords)]
+            else:
+                continue
+            words = {
+                i.value
+                for i in items
+                if isinstance(i, ast.Constant) and isinstance(i.value, str)
+            }
+            if "Approved" in words and words & WRITE_WORDS:
+                out.append((p.relative_to(root).as_posix(), node.lineno))
     return out
 
 
@@ -147,13 +164,19 @@ def test_an_argument_list_that_writes_the_approved_field_outside_the_sites_fails
     copy_of_skill,
 ):
     p = copy_of_skill / "scripts" / "lib" / "render.py"
+    before = len(p.read_text().splitlines())
     p.write_text(
         p.read_text()
-        + '\nARGS = ["api", "-X", "POST", "repos/o/r/x", "--field", "Approved"]\n'
+        + '\nARGS = [\n    "api",\n    "-X",\n    "POST",\n    "repos/o/r/x",\n    "--field",\n    "Approved",\n]\n'
     )
-    assert approved_arguments(copy_of_skill) == [
-        ("scripts/lib/render.py", len(p.read_text().splitlines()))
-    ]
+    assert approved_arguments(copy_of_skill) == [("scripts/lib/render.py", before + 2)]
+    p.write_text(
+        p.read_text()
+        + '\nread_it(["api", "repos/o/r/issues/1", "--jq", "Approved"], "Approved")\n'
+    )
+    assert (
+        len(approved_arguments(copy_of_skill)) == 1
+    )  # a read that names the field is not a write
 
 
 # ---------------------------------------------------------------- Gh.write("approved") is reachable from set_approved only
@@ -168,9 +191,15 @@ def make_fake(login="kim-sample"):
         lambda a: "-X" in a,
         ok(json.dumps({"number": 12, "issue_field_values": APPROVED_YES})),
     )
+    fake.on(  # the issue reads Approved only once a write call has been made
+        lambda a: (
+            a[:2] == ["api", f"repos/{WEB}/issues/12"] and bool(fake.write_calls())
+        ),
+        ok(json.dumps({"number": 12, "issue_field_values": APPROVED_YES})),
+    )
     fake.on(
         lambda a: a[:2] == ["api", f"repos/{WEB}/issues/12"],
-        ok(json.dumps({"number": 12, "issue_field_values": APPROVED_YES})),
+        ok(json.dumps({"number": 12, "issue_field_values": []})),
     )
     return fake
 
@@ -234,6 +263,10 @@ def test_the_passing_story_makes_exactly_one_write_call_and_reads_back_yes(
 ):
     fake = make_fake()
     g = bound(team_config, fake)
+    before = g.api_json(f"repos/{WEB}/issues/12")
+    assert (
+        livemod.approved_value(before, "Approved") == ""
+    )  # nothing is approved until the write
     res = gh.set_approved(g, good(), tmp_path)
     assert res.rc == 0
     calls = fake.write_calls()
@@ -436,3 +469,15 @@ def test_approved_refusals_lists_every_failed_condition_in_the_guard_order():
         "E-ITER-WRITE-FAILED",
         "E-ITER-WRITE-FAILED",
     ]
+
+
+def test_a_function_named_write_in_another_class_does_not_pass_as_the_site(
+    copy_of_skill,
+):
+    p = copy_of_skill / "scripts" / "lib" / "gh.py"
+    p.write_text(
+        p.read_text()
+        + f'\n\nclass Other:\n    def write(self):\n        return "repos/o/r/issues/1/{TEXT}"\n'
+    )
+    found = scan(copy_of_skill)
+    assert len(found) == 1 and found[0][0] == "scripts/lib/gh.py"
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T14.AC3 at=.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-193955/artifacts/t14-test.log:9 anchor="`<nolive> uv run pytest <tests>/test_untrusted_sites.py tests/skills/test_worker_contract.py -q` passes." chk=y,n,n,n family=missing-ac-evidence fix=Run the AC3 command as written and save its output as an artifact log: no saved run backs AC3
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
