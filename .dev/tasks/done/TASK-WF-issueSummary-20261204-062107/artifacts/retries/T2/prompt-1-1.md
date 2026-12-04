4af0b26a5c38d319fbc14b929e36a69e2ab9e202
Review one task for spec compliance.

Task brief: ## Task 2: Set the loop guard defaults to 4 and 6 and fix its docstring

In `src/superclaude/pr_submit/loop_guard.py` change `DEFAULT_MAX_ROUNDS` (line 19) from 2 to 4 and `HARD_CAP_MAX_ROUNDS` (line 20) from 5 to 6; `RoundCounter.max_rounds` (line 48) reads the constant. The `should_halt` docstring (lines 26 to 28) uses `max_rounds=2` only as a worked example of the `>=` gate; keep the gate unchanged and keep the example as an explicit-budget example, worded so it does not read as the default. Do not touch `should_halt`, `user_label`, `on_rereview` or `vanished_rereview`.

Acceptance criteria (ids in source order):
- T2.AC1: `loop_guard.DEFAULT_MAX_ROUNDS == fsm.DEFAULT_MAX_ROUNDS == 4` and `loop_guard.HARD_CAP_MAX_ROUNDS == fsm.HARD_CAP_MAX_ROUNDS == 6`, so the two independently declared copies agree.
- T2.AC2: `RoundCounter().max_rounds` is 4, and `RoundCounter(max_rounds=2)` still behaves as in `test_t_vanished_mono_irrevocable` in `tests/pr_submit/test_loop_guard.py` (line 128).
- T2.AC3: `should_halt(4, 4)` is true and `should_halt(3, 4)` is false.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: 4af0b26a5c38d319fbc14b929e36a69e2ab9e202
Diff against the start snapshot: diff --git a/src/superclaude/pr_submit/loop_guard.py b/src/superclaude/pr_submit/loop_guard.py
index 807d111b9..1c44d4814 100644
--- a/src/superclaude/pr_submit/loop_guard.py
+++ b/src/superclaude/pr_submit/loop_guard.py
@@ -16,15 +16,16 @@ from __future__ import annotations
 
 from dataclasses import dataclass
 
-DEFAULT_MAX_ROUNDS = 2
-HARD_CAP_MAX_ROUNDS = 5
+DEFAULT_MAX_ROUNDS = 4
+HARD_CAP_MAX_ROUNDS = 6
 
 
 def should_halt(round_counter: int, max_rounds: int) -> bool:
     """The round-budget HALT gate: ``round_counter >= max_rounds`` (INV-5, ``>=`` not ``>``).
 
-    Evaluated BEFORE opening each fix cycle. At ``max_rounds=2`` the gate fires once
-    the counter reaches 2 — so exactly 2 cycles (and exactly 2 pushes) occur, never 3
+    Evaluated BEFORE opening each fix cycle. With an explicit budget of
+    ``max_rounds=2`` (an example, not the default) the gate fires once the counter
+    reaches 2 — so exactly 2 cycles (and exactly 2 pushes) occur, never 3
     (the canonical off-by-one, T-626).
     """
     return round_counter >= max_rounds


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, confirmed): RoundCounter.max_rounds reads DEFAULT_MAX_ROUNDS at src/superclaude/pr_submit/loop_guard.py:48 (same file); tests/pr_submit/test_loop_guard.py reads should_halt and RoundCounter (Task 10).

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
