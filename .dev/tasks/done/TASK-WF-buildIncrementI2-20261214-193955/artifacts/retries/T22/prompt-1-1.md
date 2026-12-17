9179223ae1db238ee715f1fda08e80b4befa902b
Review one task for spec compliance.

Task brief: ## Task 22: Update the approval brief for a build that writes

In `<skill>/scripts/lib/brief.py` replace the `OPENING` sentence (line 33, "Approval records your go; nothing is written to GitHub until increment I-2.") and the checker that requires it (around line 406) with a sentence that says in plain words what a yes does: it lets `apply --approved` write the rows listed below to GitHub, in the order shown, with `approved` last for each story the watcher may start and only from the writer account. Update `<skill>/templates/build/approval-brief.md` to match, and the text of `<skill>/refs/approve.md` (lines 3 and 13). The watcher paragraph and the "Left alone" section stay. Update `<tests>/test_brief.py` for the new opening (the checker refuses a brief with the old sentence and one that has none, beside a brief with the new one).

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_brief.py <tests>/test_replay_fixture.py -q` passes; a Grep for `until increment I-2` in `<skill>` finds nothing.
- The brief still holds the watcher paragraph and the `Left alone` section.

Depends on: Task 15

AC ids (source order):
T22.AC1: `<nolive> uv run pytest <tests>/test_brief.py <tests>/test_replay_fixture.py -q` passes; a Grep for `until increment I-2` in `<skill>` finds nothing.
T22.AC2: The brief still holds the watcher paragraph and the `Left alone` section.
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
Start sha: 9179223ae1db238ee715f1fda08e80b4befa902b
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
index e113202ee..1c3ceea03 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
@@ -1,6 +1,6 @@
 # Wave 10: Live check and approval
 
-This version reads GitHub and plans the writes, but writes nothing: wave 11 is not built, so an approval records the person's go and changes nothing on any board.
+This version reads GitHub, plans the writes and, after a yes, writes them with `apply --approved` (wave 11). An approval is the person's go: without it nothing is written to any board.
 
 Order, each verb with `--run <run dir>`:
 
@@ -10,7 +10,7 @@ Order, each verb with `--run <run dir>`:
 4. `brief --root <checkout>`: builds `approval-brief.md` whole from the run files. It refuses a stale live read or write plan (`E-ITER-LIVE-STALE`), an open blocking ledger row, or a plan review that has not passed (`E-ITER-REVIEW-STALE`, exit 4). A built brief is the approval wait: exit 5 with one `DECISION NEEDED:` line that carries the exact approval line.
 5. `ruling approve --message "<the line>" --at <ISO time> --by <approver id> --channel chat|relay [--relayed-by <name>]`: records the line in `approvals.tsv` bound to the plan hash. It refuses a plan that a later live read or ruling made stale (`E-ITER-LIVE-STALE`, exit 4): run `live` and `plan-writes` again, then `brief`.
 
-The brief opens with the plan code, the models used and the reviewer-model choice. It says that approval records the go and that nothing is written to GitHub in this version. It lists what a yes would write by kind, the left-alone rows, each story's launch route (for a manual story: claim it by hand) and, for each watcher story, the watcher paragraph.
+The brief opens with the plan code, the models used and the reviewer-model choice. Its first sentence says what a yes does: it lets `apply --approved` write the rows listed below to GitHub, in the order shown, with `approved` last for each story the watcher may start and only from the writer account. It lists what a yes would write by kind, the left-alone rows, each story's launch route (for a manual story: claim it by hand) and, for each watcher story, the watcher paragraph.
 
 ## The approval line
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
index de89c6afc..f705767f4 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
@@ -30,7 +30,10 @@ TEMPLATE = SKILL_BASE / "templates" / "build" / "approval-brief.md"
 with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
     WATCHER = json.load(_fh)["watcher"]
 
-OPENING = "Approval records your go; nothing is written to GitHub until increment I-2."
+OPENING = (
+    "A yes lets `apply --approved` write the rows listed below to GitHub, in the order shown, with `approved` last for each story the watcher may start "
+    "and only from the writer account."
+)
 REVIEWER_LINE = (
     "every reviewer runs on the same model as the workers, the one `model:` line of `iterplan-worker`; their independence rests on a fresh "
     "context and a different prompt; this differs from the review panel's rule that a reviewer be of a different model class; you may decide otherwise"
@@ -403,7 +406,7 @@ def build(r: Read) -> str:
 def check_brief(
     text: str, plan_code: str, watcher_stories: int, left_alone: bool
 ) -> list:
-    """What a brief lacks: the plan code, the models and the reviewer-model statement in its first line, the opening sentence about I-2, the watcher
+    """What a brief lacks: the plan code, the models and the reviewer-model statement in its first line, the opening sentence about what a yes lets `apply` write, the watcher
     paragraph when a story is on the watcher route and the Left alone section when the write plan holds a left-alone row."""
     problems = []
     first = text.split("\n", 1)[0]
@@ -415,7 +418,7 @@ def check_brief(
         problems.append("the first line does not carry the reviewer-model statement")
     if OPENING not in text:
         problems.append(
-            "the part on what yes writes does not open with the sentence about increment I-2"
+            "the part on what yes writes does not open with the sentence about what a yes lets `apply` write"
         )
     if watcher_stories:
         missing = [
diff --git a/tests/skills/iteration_plan/test_brief.py b/tests/skills/iteration_plan/test_brief.py
index fd56d03cd..e2347ab97 100644
--- a/tests/skills/iteration_plan/test_brief.py
+++ b/tests/skills/iteration_plan/test_brief.py
@@ -122,8 +122,8 @@ def test_a_brief_is_built_on_a_current_review_and_live_read_and_is_the_approval_
     )
     assert "different model class" in first and "same model as the workers" in first
     assert (
-        "## What yes writes\n\nApproval records your go; nothing is written to GitHub until increment I-2."
-        in text
+        f"## What yes writes\n\n{brief.OPENING}" in text
+        and "until increment I-2" not in text
     )
     assert (
         "A recorded `move` ruling to an iteration writes the Iteration of that one issue at `apply`, over the value now set; it starts nothing."
@@ -254,7 +254,19 @@ def test_a_first_line_without_the_reviewer_model_statement_is_refused(
     )
 
 
-def test_a_what_yes_writes_part_without_the_i_2_opening_is_refused(
+def test_the_checker_refuses_the_old_opening_and_a_missing_one_and_passes_the_new_one():
+    old = "Approval records your go; nothing is written to GitHub until increment I-2."
+    first = "Plan code abc. Models: m, workers and reviewers w. Reviewer model: different model class, same model as the workers."
+    body = lambda opening: f"{first}\n\n## What yes writes\n\n{opening}\n"  # noqa: E731
+    sentence = "does not open with the sentence about what a yes lets `apply` write"
+    assert not brief.check_brief(body(brief.OPENING), "abc", 0, False)
+    assert any(sentence in p for p in brief.check_brief(body(old), "abc", 0, False))
+    assert any(sentence in p for p in brief.check_brief(body(""), "abc", 0, False))
+    assert "until increment I-2" not in brief.OPENING
+    assert "apply --approved" in brief.OPENING and "writer account" in brief.OPENING
+
+
+def test_a_what_yes_writes_part_without_the_opening_is_refused(
     brief_box, capsys, monkeypatch
 ):
     monkeypatch.setattr(brief, "what_yes_writes", lambda r: "Counts only.")
@@ -263,7 +275,7 @@ def test_a_what_yes_writes_part_without_the_i_2_opening_is_refused(
         capsys,
         monkeypatch,
         "opening",
-        "does not open with the sentence about increment I-2",
+        "does not open with the sentence about what a yes lets `apply` write",
     )
 
 


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `brief.OPENING` is read at brief.py:241 (the "What yes writes" part) and in `check_brief`; test_brief.py reads it. `templates/build/approval-brief.md` holds only the placeholder `{{WHAT_YES_WRITES}}` under the heading, so it carries no sentence to change. Grep for `until increment I-2` finds nothing under the skill. The two lines of refs/approve.md were reworded (the ref has no line-cap change). Acceptance run: artifacts/t22-test.log (113 passed: test_brief, the replay file, the protocol test).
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
