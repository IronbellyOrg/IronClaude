8812bbeb37ce2852ff648ebf113a87d1877a838a
Review one task for spec compliance.

Task brief: ## Task 1: Refuse a person ruling for a light person whose story is outside the light profile (B-1)

`writer_candidates` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py` keeps the people that `writers` passes (active, write access, every capability of the card's `needs`). Assignment's own test `is_candidate` in `scripts/lib/assignment.py` also requires that a person whose `load` is `light` fits the light profile (`fits_light`: card size in the light sizes, no gate, no excluded tag), and `rules_1_to_4` honours a person ruling only for a person who passes it, so `ruling add` accepts a ruling that assignment drops silently. In `writer_candidates`, after `writers`, drop each person for whom `assignment.is_candidate` is false and add the reason `outside the light profile` to the why map of that story, so the existing refusal message (`E-ITER-RULING-INVALID`, in `scripts/lib/rulings.py` `_check_value`, which already appends the why text) names it. Build the helper `assignment.Inputs(sel=inp, selected=[], shared_scope=set(), assignees={})` as `map_13` does in `scripts/lib/mapcheck.py` (lines 270 to 273), and import `assignment` inside the function, because `assignment` imports `selection`. The only caller is `ruling_context` (`scripts/iterplan.py:426`).

Add tests to `tests/skills/iteration_plan/test_rulings.py`, using the helpers already in that file: with the sample team (`lou` has load `light`, light sizes XS and S), a run whose card for WEB-12 has size L: `ruling add --kind person --key WEB-12 --value lou` is refused with `E-ITER-RULING-INVALID`, the message names the light profile and no row is written to `rulings.tsv`; the same command for a story whose card has size S is accepted (paired). Reproduce first: run the L case on the old code and record that it is accepted (`ok id=R1`).

Acceptance criteria:
- `scripts/lib/selection.py` `writer_candidates` removes a light person who fails `assignment.is_candidate` from the candidates of that story and records `outside the light profile` in `candidate_why`; `assignment` is imported inside the function.
- The refusal test for the size L story fails on the code before the change (the ruling is accepted) and passes after it, with `E-ITER-RULING-INVALID`, the light profile named in the message and no row written; the paired size S case is accepted.
- The existing tests of `tests/skills/iteration_plan/test_rulings.py` (missing capability, no write access, a person who left, no cards yet, earlier person rulings ignored) and `tests/skills/iteration_plan/test_assign.py` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:426

AC ids: T1.AC1, T1.AC2, T1.AC3, T1.AC4
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. Keep the existing codes `E-ITER-RULING-INVALID`, `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE`; no new error code, hook, agent or template.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it. Tests live in `tests/skills/iteration_plan/` or `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
Start sha: 8812bbeb37ce2852ff648ebf113a87d1877a838a
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index 5c0e43662..d04ccc0c3 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -160,14 +160,27 @@ def writer_candidates(run: state.Run, cfg: dict, facts: dict) -> tuple:
         return {}, {}
     inp = load_inputs(run, cfg, facts)
     inp = replace(inp, rulings=[r for r in inp.rulings if r["kind"] != "person"])
+    from . import assignment  # here: assignment imports this module
+
+    helper = assignment.Inputs(
+        sel=inp, selected=[], shared_scope=set(), assignees={}
+    )  # the shape mapcheck.map_13 builds to ask assignment's own candidate test
+    people = {p["id"]: p for p in inp.cfg["people"]}
     ok_by_key: dict = {}
     why_by_key: dict = {}
     for key in inp.cards:
         if not KEY.fullmatch(key):
             continue
         ok, why = writers(inp, key)
+        why_of = dict(line.split(": ", 1) for line in why)
+        for pid in list(
+            ok
+        ):  # assignment also keeps a light person to the light profile
+            if not assignment.is_candidate(helper, people[pid], key):
+                ok.remove(pid)
+                why_of[pid] = "outside the light profile"
         ok_by_key[key] = ok
-        why_by_key[key] = dict(line.split(": ", 1) for line in why)
+        why_by_key[key] = why_of
     return ok_by_key, why_by_key
 
 
diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
index d61725fcc..4aec9df3a 100644
--- a/tests/skills/iteration_plan/test_rulings.py
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -574,8 +574,8 @@ def test_driver_ruling_list_filters_by_kind_and_the_plan_hash_moves(driven, caps
 
 
 # ---------------------------------------------------------------- a person ruling is checked against the people who can write the story
-def _stories(run, needs="org-admin"):
-    """Cards for WEB-12 (needs the capability `needs`) and WEB-13 (needs nothing), with the keys and manifest the selection reads."""
+def _stories(run, needs="org-admin", size="S"):
+    """Cards for WEB-12 (needs the capability `needs`, of size `size`) and WEB-13 (needs nothing), with the keys and manifest the selection reads."""
     krow = lambda k, n: {  # noqa: E731
         "key": k,
         "repo": "sample-org/web",
@@ -598,7 +598,9 @@ def _stories(run, needs="org-admin"):
     )
     (run.path / "cards").mkdir()
     (run.path / "cards" / "batch-01.md").write_text(
-        "Status: complete\n\n" + card_text("WEB-12", needs=needs) + card_text("WEB-13"),
+        "Status: complete\n\n"
+        + card_text("WEB-12", needs=needs, size=size)
+        + card_text("WEB-13"),
         encoding="utf-8",
     )
 
@@ -674,6 +676,32 @@ def test_a_person_ruling_for_a_person_who_left_is_refused_beside_an_active_one(
     assert code == 0 and "id=R1" in lines[0], lines
 
 
+def test_a_person_ruling_for_a_light_person_on_a_story_outside_the_light_profile_is_refused(
+    driven, capsys
+):
+    _stories(
+        driven, needs="none", size="L"
+    )  # lou is `light`; the light sizes are XS and S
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
+def test_a_person_ruling_for_a_light_person_on_a_story_inside_the_light_profile_is_accepted(
+    driven, capsys
+):
+    _stories(driven, needs="none", size="S")
+    code, lines, _ = _person(capsys, driven, "lou")
+    assert code == 0 and "id=R1" in lines[0], lines
+
+
 def test_a_person_ruling_is_not_checked_against_candidates_before_the_cards_exist(
     driven, capsys
 ):

codegraph context: index_state=fresh checked_at=2026-12-17T06:06:49Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents of writer_candidates not in the diff: ruling_context (scripts/iterplan.py:426), its only caller, unchanged and reached.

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
