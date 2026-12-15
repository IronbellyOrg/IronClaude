b0de13ba27161ee2d09281dadcfb0cd49b798eca
Review one task for spec compliance.

Task brief: ## Task 5: Make `ruling approve` refuse a stale write plan

`<skill>/scripts/iterplan.py` `_approve` (line 2238) records an approval without checking that `apply-plan.tsv` is current, although `_brief` (line 2130) refuses with `live.stale_reason(run) or qa.plan_stale(run)`. Add the same check to `_approve` before the brief-file check at line 2299 (so the refusal is `E-ITER-LIVE-STALE`, not `E-ITER-APPROVAL-STALE`), after the checks of approver, channel and line: when either returns text, raise `brief.BriefError("E-ITER-LIVE-STALE", <text>, 4)`. A stale plan never gets an approval row; `ruling add` still works.

Failing-first tests in `<tests>/test_rulings.py` (the only test file that drives `ruling approve`): with a built brief, a second `live` read makes `ruling approve` exit 4 with `E-ITER-LIVE-STALE` and write no `approvals.tsv` row; a ruling added after `plan-writes` does the same; after `live` and `plan-writes` are run again, the same line is recorded.

Acceptance criteria:
- The two refusal cases fail on the base commit (the approval is recorded) and pass after; the record-after-refresh case passes on both.
- `<nolive> uv run pytest <tests>/test_rulings.py <tests>/test_brief.py <tests>/test_replay_fixture.py -q` passes.
- `<skill>/refs/approve.md` says in one line that `ruling approve` refuses a plan that a later live read or ruling made stale, and stays within 60 lines.

AC ids (source order):
T5.AC1: The two refusal cases fail on the base commit (the approval is recorded) and pass after; the record-after-refresh case passes on both.
T5.AC2: `<nolive> uv run pytest <tests>/test_rulings.py <tests>/test_brief.py <tests>/test_replay_fixture.py -q` passes.
T5.AC3: `<skill>/refs/approve.md` says in one line that `ruling approve` refuses a plan that a later live read or ruling made stale, and stays within 60 lines.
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
Start sha: b0de13ba27161ee2d09281dadcfb0cd49b798eca
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
index 4591b8019..e113202ee 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md
@@ -8,7 +8,7 @@ Order, each verb with `--run <run dir>`:
 2. `plan-writes`: writes `apply-plan.tsv`, one row per piece the release would set, from the newest live read. A row is a write (the observed value is empty, or for the Status `Backlog`), a re-read (already at the planned value) or a left-alone row (set to another value; it is never planned over and the brief lists it). Result: rows, writes, re-reads, left-alone, approved rows, deferred stories.
 3. The plan review: `refs/review.md`, target `plan`.
 4. `brief --root <checkout>`: builds `approval-brief.md` whole from the run files. It refuses a stale live read or write plan (`E-ITER-LIVE-STALE`), an open blocking ledger row, or a plan review that has not passed (`E-ITER-REVIEW-STALE`, exit 4). A built brief is the approval wait: exit 5 with one `DECISION NEEDED:` line that carries the exact approval line.
-5. `ruling approve --message "<the line>" --at <ISO time> --by <approver id> --channel chat|relay [--relayed-by <name>]`: records the line in `approvals.tsv` bound to the plan hash.
+5. `ruling approve --message "<the line>" --at <ISO time> --by <approver id> --channel chat|relay [--relayed-by <name>]`: records the line in `approvals.tsv` bound to the plan hash. It refuses a plan that a later live read or ruling made stale (`E-ITER-LIVE-STALE`, exit 4): run `live` and `plan-writes` again, then `brief`.
 
 The brief opens with the plan code, the models used and the reviewer-model choice. It says that approval records the go and that nothing is written to GitHub in this version. It lists what a yes would write by kind, the left-alone rows, each story's launch route (for a manual story: claim it by hand) and, for each watcher story, the watcher paragraph.
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 6d5e76865..92db3fcde 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -2274,6 +2274,12 @@ def _approve(ctx: Ctx, cfg: dict) -> Result:
             f"the plan code {parsed['code']} is not the current one ({code}): the plan changed, read the brief again",
             4,
         )
+    stale = (
+        live.stale_reason(run) or qa.plan_stale(run)
+    )  # the same check `brief` makes: an approval is for the write plan a later live read or ruling would not change
+    if stale:
+        stale = stale if "`plan-writes`" in stale else f"{qa.PLAN_STALE} ({stale})"
+        raise brief.BriefError("E-ITER-LIVE-STALE", stale, 4)
     problems = review.acceptance_problems(run, parsed["accept"])
     if problems:
         raise brief.BriefError(
diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
index 47387d2ef..2d6ffc05e 100644
--- a/tests/skills/iteration_plan/test_rulings.py
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -788,6 +788,38 @@ def test_ruling_approve_accepts_the_exact_line_from_chat_and_from_relay_with_a_n
     )
 
 
+def test_ruling_approve_refuses_a_plan_that_a_later_live_read_made_stale(
+    brief_box, capsys
+):  # noqa: F811
+    built(brief_box, capsys)
+    assert brief_box.drive(capsys, "live")[0] == 0  # a second full read of GitHub
+    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
+    assert code == 4 and "E-ITER-LIVE-STALE" in line, line
+    assert approvals(brief_box) == []  # a stale plan never gets an approval row
+
+
+def test_ruling_approve_refuses_a_plan_that_a_ruling_after_plan_writes_made_stale(
+    brief_box, capsys
+):  # noqa: F811
+    built(brief_box, capsys)
+    brief_box.ruling("R9", "chat", "a note after the plan was written")
+    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
+    assert code == 4 and "E-ITER-LIVE-STALE" in line, line
+    assert approvals(brief_box) == []
+
+
+def test_ruling_approve_records_the_same_line_after_live_and_plan_writes_ran_again(
+    brief_box, capsys
+):  # noqa: F811
+    built(brief_box, capsys)
+    code_before = state.plan_code(brief_box.run)
+    brief_box.refresh(capsys)  # live, then plan-writes: its bytes do not change
+    assert state.plan_code(brief_box.run) == code_before
+    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
+    assert code == 0 and "approval=A1" in line, line
+    assert len(approvals(brief_box)) == 1
+
+
 def test_ruling_approve_records_what_the_approver_dropped(brief_box, capsys):  # noqa: F811
     built(brief_box, capsys)
     code, line, _ = approve(


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `_approve` is reached only through `_ruling_approve` (iterplan.py); `qa.PLAN_STALE`, `live.stale_reason` and `qa.plan_stale` are existing helpers that `_brief` already calls the same way. Test result: 157 passed, 1 failed in the acceptance command; the failure is `test_replay_fixture.py::test_the_replay_reaches_the_approval_brief_offline` (intake exits 2 E-ITER-NO-ITERATION "no iteration on the board starts after today"), which fails identically on a clean export of the base commit (artifacts/t5-base.log in the package): a date-dependent fixture, not touched by this task. This task's own replay-dependent cases are in test_rulings.py and pass.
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
