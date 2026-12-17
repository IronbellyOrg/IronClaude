a3773c0998df0429e4924a2e03540e0c3b16a530
Review one task for spec compliance.

Task brief: ## Task 3: Give the ruling candidate check the shared scope of the plan (O-5)

`selection.writer_candidates` (`src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py`) builds `assignment.Inputs(sel=inp, selected=[], shared_scope=set(), assignees={})`, so the light-profile exclusion `shared-scope` (a light person is never given a story that sits in a merge-scope or same-owner pair, `assignment.excluded_by`) never applies to a `person` ruling that `ruling add` checks. In `scripts/lib/assignment.py`, move the computation of the shared scope out of `load_inputs` into one function, for example `shared_scope_of(run)`, that returns the same-owner pairs and the set of keys of the same-owner pairs and of the `merge-scope` rows of `plan/overlaps.tsv`, reading the files with `selection._read` as `load_inputs` does now (empty when the files are absent); `load_inputs` calls it and behaves as before. In `writer_candidates`, call it and pass its set as `shared_scope` (`assignment` is already imported there inside the function). `mapcheck.map_13` and `map_14` are not changed. The only caller of `writer_candidates` is `ruling_context` (`scripts/iterplan.py:426`).

Add tests to `tests/skills/iteration_plan/test_rulings.py`, with the helpers already there (`_stories`, `_edit_team`, `_person`, `_refused_for_the_candidates`; the sample team lists only `dependency` in `light_profile.exclude`, so add `shared-scope` to it with `_edit_team`): with a `plan/same-owner.tsv` (columns `key_a`, `key_b`, `evidence`) naming WEB-12 and WEB-13, `ruling add --kind person --key WEB-12 --value lou` (lou is light, the story is size S, `needs` none) is refused with `E-ITER-RULING-INVALID` and `outside the light profile` in the message and no row is written; the same command with no pair file is accepted (paired). Reproduce first on the old code and record that the refused case is accepted there.

Acceptance criteria:
- `assignment.load_inputs` and `selection.writer_candidates` both read the shared scope from the one new function in `scripts/lib/assignment.py`; `assignment.load_inputs` gives the same inputs as before.
- The refusal test fails on the code before the change (the ruling is accepted) and passes after it, with `E-ITER-RULING-INVALID`, `outside the light profile` in the message and no row written; the paired case is accepted; the tests of `test_assign.py` and `test_rulings.py` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:426

AC ids: T3.AC1, T3.AC2, T3.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the three tasks name. No new error code, hook, agent or template; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it. Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
- Do not push and do not touch GitHub: the session does that after the tasks.
Start sha: a3773c0998df0429e4924a2e03540e0c3b16a530
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py
index ceaff22f9..164f3a63d 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py
@@ -370,11 +370,9 @@ def _light_rule(inp, keys, theme_of, by_theme, cands, placed, split, held) -> No
 
 
 # ---------------------------------------------------------------- loading
-def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
-    sel = selection.load_inputs(run, cfg, facts)
-    rows = [
-        r for r in tables.read(run.p("plan", "selection.tsv")) if r["in_out"] == "in"
-    ]
+def shared_scope_of(run: state.Run) -> tuple:
+    """(the same-owner pairs, the set of keys whose scope is shared): the stories that the `shared-scope` light-profile tag keeps from a
+    light person. The plan builder and the ruling check both read it here, so they agree."""
     same = [
         (r["key_a"], r["key_b"]) for r in selection._read(run, "plan", "same-owner.tsv")
     ]
@@ -382,6 +380,15 @@ def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
     for r in selection._read(run, "plan", "overlaps.tsv"):
         if r["kind"] == "merge-scope":
             shared.update((r["key_a"], r["key_b"]))
+    return same, shared
+
+
+def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
+    sel = selection.load_inputs(run, cfg, facts)
+    rows = [
+        r for r in tables.read(run.p("plan", "selection.tsv")) if r["in_out"] == "in"
+    ]
+    same, shared = shared_scope_of(run)
     assignees = {
         r["key"]: [a for a in r["assignees"].split(",") if a]
         for r in selection._read(run, "issues.tsv")
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index 005df5de4..b0daa0f68 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -163,8 +163,11 @@ def writer_candidates(run: state.Run, cfg: dict, facts: dict) -> tuple:
     from . import assignment  # here: assignment imports this module
 
     helper = assignment.Inputs(
-        sel=inp, selected=[], shared_scope=set(), assignees={}
-    )  # the shape mapcheck.map_13 builds to ask assignment's own candidate test
+        sel=inp,
+        selected=[],
+        shared_scope=assignment.shared_scope_of(run)[1],
+        assignees={},
+    )  # the shape mapcheck.map_13 builds to ask assignment's own candidate test, with the stories of shared scope the plan builder sees
     people = {p["id"]: p for p in inp.cfg["people"]}
     # A batch file the workers have not filled yet still holds fill markers, or its first line `Status: incomplete`: its cards read
     # `{{RF_PLACEHOLDER:needs}}` and the like, so no person could be judged against them. Those stories do not exist yet.
diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
index 3f1ca4b75..217389760 100644
--- a/tests/skills/iteration_plan/test_rulings.py
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -702,6 +702,42 @@ def test_a_person_ruling_for_a_light_person_on_a_story_inside_the_light_profile_
     assert code == 0 and "id=R1" in lines[0], lines
 
 
+def _shared_scope_world(run):
+    """Light persons keep off the stories of `shared-scope`; WEB-12 and WEB-13 are a same-owner pair, so both are of shared scope."""
+    _stories(run, needs="none", size="S")
+    _edit_team(run, lambda t: t["light_profile"]["exclude"].append("shared-scope"))
+    (run.path / "plan").mkdir(exist_ok=True)
+    tables.write(
+        run.path / "plan" / "same-owner.tsv",
+        [{"key_a": "WEB-12", "key_b": "WEB-13", "evidence": "same files"}],
+    )
+
+
+def test_a_person_ruling_for_a_light_person_on_a_story_of_shared_scope_is_refused(
+    driven, capsys
+):
+    _shared_scope_world(driven)
+    code, lines, _ = _person(capsys, driven, "lou")
+    _refused_for_the_candidates(
+        code,
+        lines,
+        driven,
+        "is not a candidate for WEB-12",
+        "outside the light profile",
+    )
+    code, lines, _ = _person(capsys, driven, "kim")  # the paired case: kim is not light
+    assert code == 0 and "id=R1" in lines[0], lines
+
+
+def test_a_person_ruling_for_a_light_person_is_accepted_when_no_story_is_of_shared_scope(
+    driven, capsys
+):
+    _shared_scope_world(driven)
+    (driven.path / "plan" / "same-owner.tsv").unlink()
+    code, lines, _ = _person(capsys, driven, "lou")
+    assert code == 0 and "id=R1" in lines[0], lines
+
+
 STUB_CARD = "\n".join(
     f"{k}: {{{{RF_PLACEHOLDER:{k}}}}}"
     for k in (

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
