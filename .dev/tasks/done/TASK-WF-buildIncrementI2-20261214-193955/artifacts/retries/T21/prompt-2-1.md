8ebeb1e940e5a7ae68ca06b2d918eecdde64a99a
Review one task for spec compliance.

Task brief: ## Task 21: Add the opt-in live smoke test for the board write

In `<tests>/test_live_smoke.py` (today it runs the read verbs when `ITERPLAN_LIVE_CONFIG` is set) add `test_apply_live_smoke_on_a_throwaway_item`: skipped unless both `ITERPLAN_LIVE_CONFIG` and a new variable `ITERPLAN_LIVE_WRITE_ITEM` (the throwaway issue key the team names) are set; it refuses to run when the item's repository has the issue watcher enabled; it runs `apply --approved` on a plan that holds only that item, with `without approved` in the approval line unless the new variable `ITERPLAN_LIVE_WRITE_APPROVED_OK` is also set by the owner for a repository whose watcher is not enabled. By default the test is collected and skipped with a reason that names the variables and says it needs the owner's yes and a throwaway item the owner names. Nothing runs it in this plan.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_live_smoke.py -q` reports the new test as skipped, not failed, and no `gh` process starts.
- The skip reason text names both variables and the owner's yes.

Depends on: Task 17

AC ids (source order):
T21.AC1: `<nolive> uv run pytest <tests>/test_live_smoke.py -q` reports the new test as skipped, not failed, and no `gh` process starts.
T21.AC2: The skip reason text names both variables and the owner's yes.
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
Start sha: 8ebeb1e940e5a7ae68ca06b2d918eecdde64a99a
Diff against the start snapshot: diff --git a/tests/skills/iteration_plan/test_live_smoke.py b/tests/skills/iteration_plan/test_live_smoke.py
index 1ee8c7073..d2b804090 100644
--- a/tests/skills/iteration_plan/test_live_smoke.py
+++ b/tests/skills/iteration_plan/test_live_smoke.py
@@ -1,8 +1,12 @@
-"""Opt-in live smoke test: the read verbs of the driver against the real GitHub, in a subprocess.
+"""Opt-in live smoke tests against the real GitHub, in a subprocess. Two tests, two switches.
 
-Skipped unless ITERPLAN_LIVE_CONFIG names a team file (the same file `intake --config` takes) and the machine's `gh` is signed in.
-It only reads GitHub (intake, pull, carryover, ongoing) and writes only a run folder under a temporary run_root; nothing in the
-checkout, the home folder or any board changes. A subprocess is used so the fake transport of conftest.py does not apply.
+`test_the_read_verbs_run_against_the_real_github` is skipped unless ITERPLAN_LIVE_CONFIG names a team file (the same file `intake --config`
+takes) and the machine's `gh` is signed in. It only reads GitHub (intake, pull, carryover, ongoing) and writes only a run folder under a
+temporary run_root; nothing in the checkout, the home folder or any board changes.
+
+`test_apply_live_smoke_on_a_throwaway_item` WRITES to GitHub (the board row, the label, the Pipeline and Status values and, only when the
+owner allows it, `approved`) on one throwaway issue. It is skipped unless ITERPLAN_LIVE_CONFIG and ITERPLAN_LIVE_WRITE_ITEM are both set,
+and it needs the owner's yes. A subprocess is used so the fake transport of conftest.py does not apply.
 """
 
 import json
@@ -10,9 +14,14 @@ import os
 import shutil
 import subprocess
 import sys
+import time
+from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
 import pytest
+from lib import state, tables
+
+from .test_select import card_text
 
 ENV_VAR = "ITERPLAN_LIVE_CONFIG"
 DRIVER = (
@@ -25,10 +34,21 @@ DRIVER = (
     / "iterplan.py"
 )
 
-pytestmark = pytest.mark.skipif(
+WRITE_ITEM = "ITERPLAN_LIVE_WRITE_ITEM"
+APPROVED_OK = "ITERPLAN_LIVE_WRITE_APPROVED_OK"
+
+needs_config = pytest.mark.skipif(
     not os.environ.get(ENV_VAR),
     reason=f"opt-in: set {ENV_VAR} to a team file to read the real GitHub",
 )
+needs_throwaway_item = pytest.mark.skipif(
+    not (os.environ.get(ENV_VAR) and os.environ.get(WRITE_ITEM)),
+    reason=(
+        f"opt-in and WRITES to GitHub: set {ENV_VAR} to a team file and {WRITE_ITEM} to the key of a throwaway issue; "
+        "it needs the owner's yes and a throwaway item the owner names (and, only for a repository whose watcher is not enabled, "
+        f"{APPROVED_OK} to let `approved` be written)"
+    ),
+)
 
 
 def _driver(*argv, cwd):
@@ -46,6 +66,7 @@ def _driver(*argv, cwd):
     return lines[0]
 
 
+@needs_config
 def test_the_read_verbs_run_against_the_real_github(tmp_path):
     assert shutil.which("gh"), "gh is not installed"
     team = json.loads(Path(os.environ[ENV_VAR]).read_text(encoding="utf-8"))
@@ -58,3 +79,131 @@ def test_the_read_verbs_run_against_the_real_github(tmp_path):
         _driver(verb, "--run", str(run), cwd=tmp_path)
     # nothing but the run folder was written
     assert sorted(p.name for p in tmp_path.iterdir()) == ["runs", "team.json"]
+
+
+@needs_throwaway_item
+def test_apply_live_smoke_on_a_throwaway_item(tmp_path):
+    """The one test that WRITES to GitHub, on one throwaway issue the owner names. Not run by this build: it was written against the
+    fixture shapes and has never touched a real board, so its first run is the owner's, with the owner's yes.
+
+    It refuses when the item's repository has the issue watcher enabled (an `approved` there would start an agent), builds a plan
+    that holds only that item, and runs `apply --approved` with `without approved` in the approval unless the owner also sets
+    ITERPLAN_LIVE_WRITE_APPROVED_OK for a repository whose watcher is not enabled."""
+    assert shutil.which("gh"), "gh is not installed"
+    item = os.environ[WRITE_ITEM]
+    team = json.loads(Path(os.environ[ENV_VAR]).read_text(encoding="utf-8"))
+    team["run_root"] = str(tmp_path / "runs")
+    config = tmp_path / "team.json"
+    config.write_text(json.dumps(team), encoding="utf-8")
+    assert " intake ok " in _driver("intake", "--config", str(config), cwd=tmp_path)
+    (run_dir,) = sorted((tmp_path / "runs").iterdir())
+    run = state.open_run(run_dir)
+    facts = json.loads(run.p("facts.json").read_text(encoding="utf-8"))
+    prefix = item.split("-")[0]
+    repo = (facts.get("repositories") or {}).get(prefix)
+    assert repo is not None, f"{item} is not in a repository of the team file"
+    if repo.get("watched"):
+        pytest.fail(
+            f"refused: the repository of {item} has the issue watcher enabled; `approved` there would start an agent"
+        )
+    for verb in ("pull", "carryover", "ongoing"):
+        _driver(verb, "--run", str(run_dir), cwd=tmp_path)
+    cfg = json.loads(run.p("config.lock.json").read_text(encoding="utf-8"))
+    owner = next(
+        (p["id"] for p in cfg["people"] if p["role"] != "approver"),
+        cfg["people"][0]["id"],
+    )
+    # a plan that holds only this item (the shapes the fixtures use)
+    run.p("plan").mkdir(exist_ok=True)
+    run.p("cards").mkdir(exist_ok=True)
+    run.p("cards", "batch-01.md").write_text(
+        "Status: complete\n\n" + card_text(item, **{"hard-depends-on": "none"}),
+        encoding="utf-8",
+    )
+    tables.write(
+        run.p("plan", "selection.tsv"),
+        [
+            {
+                "key": item,
+                "in_out": "in",
+                "reason": "ready",
+                "detail": "",
+                "fit": "ready",
+                "size": "S",
+                "priority": "Medium",
+                "theme": "T",
+                "title": "throwaway",
+            }
+        ],
+    )
+    tables.write(
+        run.p("manifest.tsv"),
+        [{"key": item, "input_file": f"inputs/{item}.md", "batch": "01"}],
+    )
+    tables.write(
+        run.p("plan", "themes.tsv"),
+        [
+            {
+                "theme": "T",
+                "feature": "other",
+                "feature_reason": "none",
+                "owner": owner,
+                "basis": "most-held",
+                "stories": item,
+            }
+        ],
+    )
+    tables.write(
+        run.p("plan", "assignment.tsv"),
+        [
+            {
+                "key": item,
+                "person": owner,
+                "rule": "theme-owner",
+                "theme": "T",
+                "split_rule": "",
+                "start_check": "no",
+                "detail": "",
+            }
+        ],
+    )
+    run.p("plan", "map.json").write_text(
+        json.dumps({"stories": {item: {"owner": owner, "rank": 0}}}), encoding="utf-8"
+    )
+    _driver("live", "--run", str(run_dir), cwd=tmp_path)
+    _driver("plan-writes", "--run", str(run_dir), cwd=tmp_path)
+    without = "" if os.environ.get(APPROVED_OK) else "approved"
+    at = datetime.now(timezone.utc).replace(microsecond=0) - timedelta(seconds=1)
+    tables.append(
+        run.p("approvals.tsv"),
+        {
+            "id": "A1",
+            "time": at.strftime("%Y-%m-%dT%H:%M:%SZ"),
+            "approver": cfg["writer"],
+            "plan_code": state.plan_code(run),
+            "plan_hash": state.plan_hash(run),
+            "line": f"live smoke test of {item}"
+            + (f" without {without}" if without else ""),
+            "channel": "chat",
+            "relayed_by": "",
+            "without": without,
+            "no_publish": "yes",
+            "accept_findings": "",
+        },
+    )
+    time.sleep(2)  # the newest live read has to be later than the approval
+    _driver("live", "--run", str(run_dir), cwd=tmp_path)
+    _driver("plan-writes", "--run", str(run_dir), cwd=tmp_path)
+    assert " apply ok " in _driver(
+        "apply", "--approved", "A1", "--run", str(run_dir), cwd=tmp_path
+    )
+    assert {
+        r["state"]
+        for r in tables.read(run.p("apply-journal.tsv"))
+        if r["state"] != "intent"
+    } <= {
+        "verified",
+        "already-correct",
+        "left-alone",
+        "restricted",
+    }


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): test-only task. The fix pass changed only the module docstring of test_live_smoke.py (it now names both tests and says which one writes); the probe of that family (docstring or comment that says read-only in a file that writes) finds no other site. Acceptance run: artifacts/t21-test.log (2 skipped).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_plan/test_live_smoke.py b/tests/skills/iteration_plan/test_live_smoke.py
index b6819a297..d2b804090 100644
--- a/tests/skills/iteration_plan/test_live_smoke.py
+++ b/tests/skills/iteration_plan/test_live_smoke.py
@@ -1,8 +1,12 @@
-"""Opt-in live smoke test: the read verbs of the driver against the real GitHub, in a subprocess.
+"""Opt-in live smoke tests against the real GitHub, in a subprocess. Two tests, two switches.
 
-Skipped unless ITERPLAN_LIVE_CONFIG names a team file (the same file `intake --config` takes) and the machine's `gh` is signed in.
-It only reads GitHub (intake, pull, carryover, ongoing) and writes only a run folder under a temporary run_root; nothing in the
-checkout, the home folder or any board changes. A subprocess is used so the fake transport of conftest.py does not apply.
+`test_the_read_verbs_run_against_the_real_github` is skipped unless ITERPLAN_LIVE_CONFIG names a team file (the same file `intake --config`
+takes) and the machine's `gh` is signed in. It only reads GitHub (intake, pull, carryover, ongoing) and writes only a run folder under a
+temporary run_root; nothing in the checkout, the home folder or any board changes.
+
+`test_apply_live_smoke_on_a_throwaway_item` WRITES to GitHub (the board row, the label, the Pipeline and Status values and, only when the
+owner allows it, `approved`) on one throwaway issue. It is skipped unless ITERPLAN_LIVE_CONFIG and ITERPLAN_LIVE_WRITE_ITEM are both set,
+and it needs the owner's yes. A subprocess is used so the fake transport of conftest.py does not apply.
 """
 
 import json
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=tests/skills/iteration_plan/test_live_smoke.py:3-5 anchor="It only reads GitHub (intake, pull, carryover, ongoing) and writes only a run folder under a temporary run_root; nothing in the checkout, the home folder or any board changes." chk=n,y,n,n family=docstring-stale fix=edit the module docstring to say the read test only reads and the new write test writes to the throwaway item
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
