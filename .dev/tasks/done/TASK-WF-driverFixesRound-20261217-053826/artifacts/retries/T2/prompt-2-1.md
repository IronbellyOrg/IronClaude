d56c4f1ab557a670376290bf50d966126b0ba8c9
Review one task for spec compliance.

Task brief: ## Task 2: Judge no story whose card file is still an unfilled stub (M-1)

`writer_candidates` only checks that `cards/batch-*.md` files exist. A stub file written by `prepare` still holds fill markers and its first line `Status: incomplete`, so a card field such as `needs` reads `{{RF_PLACEHOLDER:needs}}`, nobody has that capability and every person ruling is refused with `person: 'kim' is not a candidate for WEB-13 (lacks {{RF_PLACEHOLDER:needs}})`; the old code accepted it. In `writer_candidates` in `scripts/lib/selection.py`, find the batch files that are still stubs, that is a file whose text matches `FILL` (the fill-marker pattern of `scripts/lib/workers.py`, line 40) or whose first line equals `STUB_FIRST_LINE` (same file, line 45), parse each with `cards.parse_cards`, and give the stories of those files no entry in either returned map, so `_check_value` judges nothing for them. Stories of filled files are still judged. Reuse `workers.FILL` and `workers.STUB_FIRST_LINE`; if the import makes a cycle, import `workers` inside the function.

Add tests to `tests/skills/iteration_plan/test_rulings.py`: (a) a card file of the real stub shape (a fill marker in the `needs` field, first line `Status: incomplete`): a person ruling for a story of that file is accepted; (b) a file whose first line is `Status: incomplete` and which holds no fill marker is also treated as not yet existing, so the ruling is accepted; (c) paired: a filled and checked file in the same run (first line not `Status: incomplete`) is still judged, so a person without write access is refused. Reproduce first: run (a) and (b) on the old code and record the refusal.

Acceptance criteria:
- `writer_candidates` returns no entry for a story whose batch file matches `workers.FILL` or starts with `workers.STUB_FIRST_LINE`, and still returns entries for stories of filled files; `writer_candidates` is still empty while `manifest.tsv`, `keys.tsv` or the card files are missing.
- Tests (a) and (b) fail on the code before the change (the ruling is refused) and pass after it; test (c) passes before and after.
- The tests of Task 1 and the existing tests of `tests/skills/iteration_plan/test_rulings.py` pass.

AC ids: T2.AC1, T2.AC2, T2.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. Keep the existing codes `E-ITER-RULING-INVALID`, `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE`; no new error code, hook, agent or template.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it. Tests live in `tests/skills/iteration_plan/` or `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
Start sha: d56c4f1ab557a670376290bf50d966126b0ba8c9
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index d04ccc0c3..6fb328a09 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -12,7 +12,7 @@ import re
 from dataclasses import dataclass, field, replace
 from pathlib import Path
 
-from . import cards, rulings, snapshot, state, tables, themes
+from . import cards, rulings, snapshot, state, tables, themes, workers
 from . import keys as keymod
 
 SKILL_BASE = Path(__file__).resolve().parents[2]
@@ -166,16 +166,25 @@ def writer_candidates(run: state.Run, cfg: dict, facts: dict) -> tuple:
         sel=inp, selected=[], shared_scope=set(), assignees={}
     )  # the shape mapcheck.map_13 builds to ask assignment's own candidate test
     people = {p["id"]: p for p in inp.cfg["people"]}
+    # A batch file the workers have not filled yet still holds fill markers, or its first line `Status: incomplete`: its cards read
+    # `{{RF_PLACEHOLDER:needs}}` and the like, so no person could be judged against them. Those stories do not exist yet.
+    unfilled: set = set()
+    for f in sorted(run.p("cards").glob("batch-*.md")):
+        text = f.read_text(encoding="utf-8")
+        if (
+            workers.FILL.search(text)
+            or text.split("\n", 1)[0] == workers.STUB_FIRST_LINE
+        ):
+            unfilled |= set(cards.parse_cards(text))
     ok_by_key: dict = {}
     why_by_key: dict = {}
     for key in inp.cards:
-        if not KEY.fullmatch(key):
+        if not KEY.fullmatch(key) or key in unfilled:
             continue
         ok, why = writers(inp, key)
         why_of = dict(line.split(": ", 1) for line in why)
-        for pid in list(
-            ok
-        ):  # assignment also keeps a light person to the light profile
+        # assignment also keeps a light person to the light profile
+        for pid in list(ok):
             if not assignment.is_candidate(helper, people[pid], key):
                 ok.remove(pid)
                 why_of[pid] = "outside the light profile"
diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
index 4aec9df3a..3f1ca4b75 100644
--- a/tests/skills/iteration_plan/test_rulings.py
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -17,7 +17,7 @@ SKILL = (
     / "sc-iteration-plan-protocol"
 )
 sys.path.insert(0, str(SKILL / "scripts"))
-from lib import brief, qa, review, rulings, state, tables  # noqa: E402
+from lib import brief, qa, review, rulings, state, tables, workers  # noqa: E402
 
 from .test_brief import brief_box  # noqa: E402,F401
 from .test_ongoing_live import world  # noqa: E402,F401
@@ -702,6 +702,67 @@ def test_a_person_ruling_for_a_light_person_on_a_story_inside_the_light_profile_
     assert code == 0 and "id=R1" in lines[0], lines
 
 
+STUB_CARD = "\n".join(
+    f"{k}: {{{{RF_PLACEHOLDER:{k}}}}}"
+    for k in (
+        "theme",
+        "still-relevant",
+        "size",
+        "architecture-change",
+        "hard-depends-on",
+        "gate",
+        "priority-proposal",
+        "iteration-fit",
+        "needs",
+        "open-questions",
+    )
+)
+
+
+def test_a_person_ruling_is_accepted_while_the_card_file_is_still_an_unfilled_stub(
+    driven, capsys
+):
+    _stories(driven)
+    # the file as `prepare` writes it: first line `Status: incomplete`, every field a fill marker
+    stub = "Status: incomplete\n\n" + "".join(
+        f"## {k}\n{STUB_CARD}\n\n" for k in ("WEB-12", "WEB-13")
+    )
+    (driven.path / "cards" / "batch-01.md").write_text(stub, encoding="utf-8")
+    code, lines, _ = _person(capsys, driven, "lou")  # a stub's `needs` is no capability
+    assert code == 0 and "id=R1" in lines[0], lines
+
+
+def test_a_card_file_still_marked_incomplete_is_not_judged_even_with_no_marker_left(
+    driven, capsys
+):
+    _stories(driven)  # lou lacks org-admin, which the card of WEB-12 needs
+    card = driven.path / "cards" / "batch-01.md"
+    card.write_text(
+        card.read_text(encoding="utf-8").replace(
+            "Status: complete", workers.STUB_FIRST_LINE, 1
+        ),
+        encoding="utf-8",
+    )
+    code, lines, _ = _person(capsys, driven, "lou")
+    assert code == 0 and "id=R1" in lines[0], lines
+
+
+def test_a_filled_card_file_is_still_judged_beside_an_unfilled_one(driven, capsys):
+    _stories(driven)
+    (driven.path / "cards" / "batch-01.md").write_text(
+        "Status: incomplete\n\n## WEB-12\n" + STUB_CARD + "\n", encoding="utf-8"
+    )
+    (driven.path / "cards" / "batch-02.md").write_text(
+        "Status: complete\n\n" + card_text("WEB-13"), encoding="utf-8"
+    )
+    _edit_team(driven, lambda t: t["people"][1]["access"].update({"WEB": "read"}))
+    # the control: the filled file is judged as before the change, so this passes on the old code and on the new
+    code, lines, _ = _person(capsys, driven, "lou", "WEB-13")  # lou cannot write
+    _refused_for_the_candidates(
+        code, lines, driven, "is not a candidate for WEB-13", "no write access on WEB"
+    )
+
+
 def test_a_person_ruling_is_not_checked_against_candidates_before_the_cards_exist(
     driven, capsys
 ):

codegraph context: index_state=fresh checked_at=2026-12-17T06:06:49Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents of writer_candidates not in the diff: ruling_context (scripts/iterplan.py:426), its only caller, unchanged. selection now imports workers: workers imports only state and tables, no import cycle.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
index 61128cc2e..3f1ca4b75 100644
--- a/tests/skills/iteration_plan/test_rulings.py
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -756,18 +756,11 @@ def test_a_filled_card_file_is_still_judged_beside_an_unfilled_one(driven, capsy
         "Status: complete\n\n" + card_text("WEB-13"), encoding="utf-8"
     )
     _edit_team(driven, lambda t: t["people"][1]["access"].update({"WEB": "read"}))
-    assert (
-        _person(capsys, driven, "lou", "WEB-12")[0] == 0
-    )  # the stub's story: no judgment yet
-    code, lines, _ = _person(
-        capsys, driven, "lou", "WEB-13"
-    )  # the filled one: lou cannot write
-    _refused_for_the_candidates_after_one_row(code, lines, "no write access on WEB")
-
-
-def _refused_for_the_candidates_after_one_row(code, lines, *reason_words):
-    assert code == 2 and "E-ITER-RULING-INVALID" in lines[0], lines
-    assert all(w in lines[0] for w in reason_words), lines[0]
+    # the control: the filled file is judged as before the change, so this passes on the old code and on the new
+    code, lines, _ = _person(capsys, driven, "lou", "WEB-13")  # lou cannot write
+    _refused_for_the_candidates(
+        code, lines, driven, "is not a candidate for WEB-13", "no write access on WEB"
+    )
 
 
 def test_a_person_ruling_is_not_checked_against_candidates_before_the_cards_exist(

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC2 at=tests/skills/iteration_plan/test_rulings.py:759 anchor="test (c) passes before and after" chk=y,n,n,n family=T2-test-c-mixed-assertions fix=take the stub-story assertion out of test (c) first=start origin=new: Test (c) first assertion needs a stub-file ruling accepted, which the old code refuses, so (c) fails before the change.

Saved-probe re-check hit locations (may be empty): 24:728:        f"## {k}\n{STUB_CARD}\n\n" for k in ("WEB-12", "WEB-13")
25:738:    _stories(driven)  # lou lacks org-admin, which the card of WEB-12 needs
26:753:        "Status: incomplete\n\n## WEB-12\n" + STUB_CARD + "\n", encoding="utf-8"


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
