2b91750fb8a2e0eb74f9ecd36464394c1f1dde46
Review one task for spec compliance.

Task brief: ## Task 3: Check a person ruling against the candidates of the story (D-3)

`_check_value` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py` refuses a `person` ruling whose value is not in `ctx["candidates"][key]` when that entry exists, but `ruling_context` in `scripts/iterplan.py` builds `"candidates": {}` and never fills it, so a `person` ruling that selection rule 15 (`no-writer`) or assignment will drop is accepted silently. Add one function to `scripts/lib/selection.py`, for example `writer_candidates(run, cfg, facts)`, that returns for each story key of the run's cards the person ids that pass the candidate filter of `writers` (active, `write` access on the repository by the config and the live read, every capability of the card's `needs`) and, for each person who does not pass, the one line of `writers` that says why; it builds the inputs with `load_inputs` and ignores every `person` ruling (replace `inp.rulings` by the rulings of other kinds, for example with `dataclasses.replace`). When `manifest.tsv`, `keys.tsv` or `cards/batch-*.md` is missing it returns empty maps and nothing is refused. Change `ruling_context(run)` to `ruling_context(run, cfg=None, facts=None)`: with both given it fills `ctx["candidates"]` and a `ctx["candidate_why"]` map from that function (facts are read like `_facts(ctx)` does, from `facts.json`, and are empty when the file is missing); called with the run only (as `tests/skills/iteration_plan/test_map.py::test_the_proposals_of_the_map_feed_the_task_merge_ruling_check` does) it behaves as before. `_ruling_add` passes `cfg` and the facts. In `_check_value` keep the existing refusal and make its message `person: <id> is not a candidate for <key>` followed by ` (<why>)` when `ctx["candidate_why"]` holds a reason for that person; it stays `E-ITER-RULING-INVALID`, exit 2, and the order of the other checks does not change.

Add tests in `tests/skills/iteration_plan/test_rulings.py` (use its existing run fixtures, `plan_box` or `live_box`, after cards exist) : `ruling add --kind person --key WEB-12 --value <person>` for a person whose config access on the repository of WEB-12 is not `write`, for an inactive person, and for a person who lacks a capability that the card of WEB-12 lists in `needs` is refused with `E-ITER-RULING-INVALID`, the reason in the message, and no row is written to `rulings.tsv`; the same command for a person who passes is accepted (the paired case); and on a run where `cards/` does not exist yet, the same command is not refused by the candidate check. Reproduce first: run the refused cases on the old code and record that the ruling is accepted.

Acceptance criteria:
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py` has the candidate function, `ruling_context` in `scripts/iterplan.py` fills `candidates` and `candidate_why` when it is given the config and the facts, and `_ruling_add` passes them; `scripts/lib/rulings.py` shows the reason in its message; `data/error-codes.json` is unchanged.
- The new refused cases fail on the code before the change (the ruling is accepted) and pass after it; the accepted pair and the no-cards case pass on both.
- `uv run pytest tests/skills/iteration_plan/test_rulings.py tests/skills/iteration_plan/test_select.py tests/skills/iteration_plan/test_assign.py tests/skills/iteration_plan/test_map.py` still pass, including `test_the_proposals_of_the_map_feed_the_task_merge_ruling_check`.

AC ids: T3.AC1, T3.AC2, T3.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Do not touch the worker guard hook, the worker agent, the templates, or any file outside the skill (`src/superclaude/skills/sc-iteration-plan-protocol/`), its tests under `tests/skills/`, the design page `docs/designs/sc-iteration-plan.md`, the command `src/superclaude/commands/iteration-plan.md` and the user guide `docs/user-guide/commands.md`.
- No new error code is added: D-3 uses the existing `E-ITER-RULING-INVALID`; `data/error-codes.json` and its test stay as they are.
- Every new test for D-1 to D-4 is run on the code before the fix and shown to fail (the task's report says which defects reproduced and which did not), then run after the fix.
- Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`; the driver is imported as `iterplan` and the modules as `lib.*` (see the top of `tests/skills/iteration_plan/test_worker_preflight.py`).
- Closing checks of the source, run by the executor before the plan is finished (F1): `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file, and, through `uv run pytest`, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/`, `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`, the data-file and error-code tests, and the whole suite as CI runs it (`uv run pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`). The known local failures that need this machine's real `claude` binary, `ruff` inside a throwaway environment or a `git add` of an ignored file are not caused by this work.
Start sha: 2b91750fb8a2e0eb74f9ecd36464394c1f1dde46
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index d2c346c8a..b336af353 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -423,9 +423,22 @@ def _main(argv: list[str] | None = None) -> int:
 
 
 # ---------------------------------------------------------------- shared verbs: ruling add, ruling list, quiet
-def ruling_context(run: state.Run) -> dict:
-    """What a ruling's value is checked against, read from files the run already holds (absent files give empty facts)."""
-    ctx: dict = {"assignees": {}, "proposed_merges": {}, "candidates": {}}
+def ruling_context(
+    run: state.Run, cfg: dict | None = None, facts: dict | None = None
+) -> dict:
+    """What a ruling's value is checked against, read from files the run already holds (absent files give empty facts). With the team
+    file and the facts it also holds, for each story of the cards, the people who can write it (`candidates`) and why each other
+    person cannot (`candidate_why`); without them, or before the cards exist, nothing is judged about a person ruling."""
+    ctx: dict = {
+        "assignees": {},
+        "proposed_merges": {},
+        "candidates": {},
+        "candidate_why": {},
+    }
+    if cfg is not None and facts is not None:
+        ctx["candidates"], ctx["candidate_why"] = selection.writer_candidates(
+            run, cfg, facts
+        )
     on = run.p("ongoing.tsv")
     if on.is_file():
         for row in tables.read(on):
@@ -456,7 +469,8 @@ def _ruling_add_args(p: argparse.ArgumentParser) -> None:
 def _ruling_add(ctx: Ctx) -> Result:
     a = ctx.args
     cfg = ctx.config()
-    rctx = ruling_context(ctx.run)
+    facts = _facts(ctx) if ctx.run.p("facts.json").is_file() else {}
+    rctx = ruling_context(ctx.run, cfg, facts)
     prior = rulings.latest(ctx.run, a.kind, a.key)
     if prior:
         rctx["before"] = prior["value"]
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py
index f3af1b7ac..14e49e0e2 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py
@@ -163,7 +163,11 @@ def _check_value(
             _bad(f"person: {value!r} is not an active person")
         cands = ctx.get("candidates", {}).get(key)
         if cands is not None and value not in cands:
-            _bad(f"person: {value!r} is not a candidate for {key}")
+            why = ctx.get("candidate_why", {}).get(key, {}).get(value)
+            _bad(
+                f"person: {value!r} is not a candidate for {key}"
+                + (f" ({why})" if why else "")
+            )
     elif kind == "theme-owner":
         if not key.strip():
             _bad("theme-owner: the key must name a theme")
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index a8b866c28..78e85762a 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -9,7 +9,7 @@ from __future__ import annotations
 
 import json
 import re
-from dataclasses import dataclass, field
+from dataclasses import dataclass, field, replace
 from pathlib import Path
 
 from . import cards, rulings, snapshot, state, tables, themes
@@ -148,6 +148,29 @@ def writers(inp: Inputs, key: str) -> tuple:
     return ok, why
 
 
+def writer_candidates(run: state.Run, cfg: dict, facts: dict) -> tuple:
+    """({story key: person ids that pass the candidate filter}, {story key: {person id: why the person does not pass}}) for every card
+    of the run, as selection would compute them with no `person` ruling in force. The two maps are empty while the keys, the manifest
+    or the cards are not there yet, so nothing is judged before the cards exist."""
+    if (
+        not run.p("manifest.tsv").is_file()
+        or not run.p("keys.tsv").is_file()
+        or not list(run.p("cards").glob("batch-*.md"))
+    ):
+        return {}, {}
+    inp = load_inputs(run, cfg, facts)
+    inp = replace(inp, rulings=[r for r in inp.rulings if r["kind"] != "person"])
+    ok_by_key: dict = {}
+    why_by_key: dict = {}
+    for key in inp.cards:
+        if not KEY.fullmatch(key):
+            continue
+        ok, why = writers(inp, key)
+        ok_by_key[key] = ok
+        why_by_key[key] = dict(line.split(": ", 1) for line in why)
+    return ok_by_key, why_by_key
+
+
 def first_rules(inp: Inputs, row: dict) -> tuple:
     """(in_out, reason, detail) by rules 1 to 14 for one issue."""
     key = row["key"]
diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
index 8e6187849..d61725fcc 100644
--- a/tests/skills/iteration_plan/test_rulings.py
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -29,6 +29,7 @@ from .test_review_loop import (  # noqa: E402,F401
     plan_box,
     review_round,
 )
+from .test_select import card_text  # noqa: E402
 
 NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
 QUOTE = 'Kim wrote: "yes, put it in"'
@@ -572,6 +573,123 @@ def test_driver_ruling_list_filters_by_kind_and_the_plan_hash_moves(driven, caps
     assert "count=2" in lines[0]
 
 
+# ---------------------------------------------------------------- a person ruling is checked against the people who can write the story
+def _stories(run, needs="org-admin"):
+    """Cards for WEB-12 (needs the capability `needs`) and WEB-13 (needs nothing), with the keys and manifest the selection reads."""
+    krow = lambda k, n: {  # noqa: E731
+        "key": k,
+        "repo": "sample-org/web",
+        "repo_node_id": "R1",
+        "number": str(n),
+        "issue_node_id": f"I{n}",
+        "state": "open",
+        "title": f"T {k}",
+        "assignees": "",
+        "board_item_id": "",
+        "iteration": "",
+    }
+    tables.write(run.path / "keys.tsv", [krow("WEB-12", 12), krow("WEB-13", 13)])
+    tables.write(
+        run.path / "manifest.tsv",
+        [
+            {"key": k, "input_file": f"inputs/{k}.md", "batch": "01"}
+            for k in ("WEB-12", "WEB-13")
+        ],
+    )
+    (run.path / "cards").mkdir()
+    (run.path / "cards" / "batch-01.md").write_text(
+        "Status: complete\n\n" + card_text("WEB-12", needs=needs) + card_text("WEB-13"),
+        encoding="utf-8",
+    )
+
+
+def _edit_team(run, change):
+    p = run.path / "config.lock.json"
+    team = json.loads(p.read_text())
+    change(team)
+    p.write_text(json.dumps(team))
+
+
+def _person(capsys, run, person, key="WEB-12"):
+    return _driver(
+        capsys,
+        run,
+        "ruling",
+        "add",
+        "--kind",
+        "person",
+        "--key",
+        key,
+        "--value",
+        person,
+        "--reason",
+        "r",
+        "--source",
+        'Kim: "put him on it"',
+    )
+
+
+def _refused_for_the_candidates(code, lines, run, *reason_words):
+    assert code == 2 and "E-ITER-RULING-INVALID" in lines[0], lines
+    assert all(w in lines[0] for w in reason_words), lines[0]
+    assert rulings.list_rulings(run, None) == []  # no row was written
+
+
+def test_a_person_ruling_for_someone_who_lacks_a_capability_the_card_needs_is_refused(
+    driven, capsys
+):
+    _stories(driven)
+    code, lines, _ = _person(capsys, driven, "lou")  # lou has no capability
+    _refused_for_the_candidates(
+        code, lines, driven, "is not a candidate for WEB-12", "lacks org-admin"
+    )
+    code, lines, _ = _person(capsys, driven, "kim")  # the paired case: kim has it
+    assert code == 0 and "id=R1" in lines[0], lines
+
+
+def test_a_person_ruling_for_someone_with_no_write_access_on_the_repository_is_refused(
+    driven, capsys
+):
+    _stories(driven)
+    _edit_team(driven, lambda t: t["people"][1]["access"].update({"WEB": "read"}))
+    code, lines, _ = _person(capsys, driven, "lou", "WEB-13")
+    _refused_for_the_candidates(
+        code, lines, driven, "is not a candidate for WEB-13", "no write access on WEB"
+    )
+    code, lines, _ = _person(capsys, driven, "kim", "WEB-13")
+    assert code == 0 and "id=R1" in lines[0], lines
+
+
+def test_a_person_ruling_for_a_person_who_left_is_refused_beside_an_active_one(
+    driven, capsys
+):
+    _stories(driven)
+    _edit_team(
+        driven,
+        lambda t: t["people"][1].update({"status": "left", "since": "2026-11-01"}),
+    )
+    code, lines, _ = _person(capsys, driven, "lou", "WEB-13")
+    _refused_for_the_candidates(code, lines, driven, "lou", "not an active person")
+    code, lines, _ = _person(capsys, driven, "kim", "WEB-13")
+    assert code == 0 and "id=R1" in lines[0], lines
+
+
+def test_a_person_ruling_is_not_checked_against_candidates_before_the_cards_exist(
+    driven, capsys
+):
+    assert not (driven.path / "cards").exists()
+    code, lines, _ = _person(capsys, driven, "lou")  # lou would lack org-admin later
+    assert code == 0 and "id=R1" in lines[0], lines
+
+
+def test_the_candidates_ignore_the_person_rulings_already_in_force(driven, capsys):
+    _stories(driven)
+    assert _person(capsys, driven, "kim", "WEB-13")[0] == 0
+    # with kim forced for WEB-13, lou is still a candidate there: the check reads the people, not the earlier ruling
+    code, lines, _ = _person(capsys, driven, "lou", "WEB-13")
+    assert code == 0 and "id=R2" in lines[0], lines
+
+
 # ---------------------------------------------------------------- the strictest member of a ledger row (design section 10), and what blocks the later steps
 def ledger_run(run, rows, reports):
     """A run holding the ledger the engine would have written for the plan loop: `rows` is [(lid, status, [(round, finding id)])] and `reports`

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T3-after.log (full contents) ---
# T3 after the fix
$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/skills/iteration_plan/test_rulings.py tests/skills/iteration_plan/test_select.py tests/skills/iteration_plan/test_assign.py tests/skills/iteration_plan/test_map.py -q

============================= 229 passed in 7.25s ==============================
$ git diff --stat -- src/superclaude/skills/sc-iteration-plan-protocol/data (empty: error-codes.json unchanged)
0
$ ruff check and ruff format --check on the four changed files
All checks passed!
4 files already formatted

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T3-before.log (full contents) ---
# T3 before the fix (old code, tests added)
$ uv run pytest tests/skills/iteration_plan/test_rulings.py -k "person_ruling or candidates_ignore" -q
E   assert (0 == 2)
E   assert (0 == 2)
FAILED tests/skills/iteration_plan/test_rulings.py::test_a_person_ruling_for_someone_who_lacks_a_capability_the_card_needs_is_refused
FAILED tests/skills/iteration_plan/test_rulings.py::test_a_person_ruling_for_someone_with_no_write_access_on_the_repository_is_refused
================== 2 failed, 3 passed, 53 deselected in 0.76s ==================
# the refused cases fail because the ruling is accepted (assert 0 == 2); the left-person, no-cards and ignore-person-rulings tests pass on both


Codegraph context
index_state: fresh
checked_at: 2026-12-17T04:04:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols not in the diff (Grep of src/ and tests/, call sites read): ruling_context is called at scripts/iterplan.py (in _ruling_add, in the diff) and at tests/skills/iteration_plan/test_map.py:854 with the run only (still valid: cfg and facts default to None). The `_check_value` person branch in scripts/lib/rulings.py is reached only through rulings.add, which _ruling_add and tests/skills/iteration_plan/test_rulings.py call. writer_candidates is new; it calls load_inputs and writers in selection.py unchanged. The whole folder tests/skills/iteration_plan/ passes (1103 passed, 2 skipped).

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
