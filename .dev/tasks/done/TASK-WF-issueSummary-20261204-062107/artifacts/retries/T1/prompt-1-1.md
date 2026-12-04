86fb2d9603c15504598ff7c72b71ce039ec79cda
Review one task for spec compliance.

Task brief: ## Task 1: Set the FSM round defaults, hard cap and parser error to 4, 6 and 6

In `src/superclaude/pr_submit/fsm.py` change `DEFAULT_MAX_ROUNDS` (line 32) from 2 to 4, `HARD_CAP_MAX_ROUNDS` (line 33) from 5 to 6, and `MAX_ROUNDS_ERROR` (line 45) to `"--max-rounds hard cap is 6"`. Update the `parse_args` docstring (line 128) that says "hard cap of 5". `SkillArgs.max_rounds` (line 61), the `--max-rounds` argument default in `build_arg_parser` (line 88), `RunConfig.max_rounds` (line 915) and the two `ctx.get("max_rounds", DEFAULT_MAX_ROUNDS)` fallbacks in `transition` (lines 810 and 819) already read `DEFAULT_MAX_ROUNDS`; leave them reading the constant. Leave `clamp_max_rounds` (line 185, default `hard=1`), `should_halt_rounds`, `DEFAULT_MONITOR` and the monitor `choices=[0, 1, 2, 3]` unchanged.

Acceptance criteria (ids in source order):
- T1.AC1: `parse_args([]).max_rounds` and `SkillArgs().max_rounds` and `RunConfig().max_rounds` are 4; `parse_args(["--max-rounds", "6"]).max_rounds` is 6; `parse_args(["--max-rounds", "7"])` raises `ValueError` whose message is exactly `--max-rounds hard cap is 6`.
- T1.AC2: `parse_args(["--max-rounds", "0"]).max_rounds` is 0 and `parse_args(["--max-rounds", "-1"])` still raises the `>= 0` error; `parse_args([]).monitor` is still 3.
- T1.AC3: No other text in `src/superclaude/pr_submit/fsm.py` still states a default of 2 or a cap of 5 (a Grep for `hard cap` and `default` over the file finds only the new numbers).
- T1.AC4: Dependents that read the constants keep working: `tests/pr_submit/test_skill_parse.py` and `tests/pr_submit/test_conflict_e2e.py` import `DEFAULT_MAX_ROUNDS` from this module and are updated in Tasks 9 and 12.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: 86fb2d9603c15504598ff7c72b71ce039ec79cda
Diff against the start snapshot: diff --git a/src/superclaude/pr_submit/fsm.py b/src/superclaude/pr_submit/fsm.py
index da314303d..6869c3853 100644
--- a/src/superclaude/pr_submit/fsm.py
+++ b/src/superclaude/pr_submit/fsm.py
@@ -29,8 +29,8 @@ from .severity_router import ROUTE_REPORT_ONLY, remap_severity, route
 
 # Defaults (spec FR-1.1 / FR-2.3).
 DEFAULT_MONITOR = 3
-DEFAULT_MAX_ROUNDS = 2
-HARD_CAP_MAX_ROUNDS = 5
+DEFAULT_MAX_ROUNDS = 4
+HARD_CAP_MAX_ROUNDS = 6
 MIN_POLL_INTERVAL = 30
 DEFAULT_TIMEOUT = 600
 DEFAULT_SILENCE_TIMEOUT = 300
@@ -42,7 +42,7 @@ DEFAULT_CONFLICT_MAX_TIER = 0
 DEFAULT_MERGE_GUARD = "draft"
 
 POLL_INTERVAL_ERROR = "minimum is 30 seconds"
-MAX_ROUNDS_ERROR = "--max-rounds hard cap is 5"
+MAX_ROUNDS_ERROR = "--max-rounds hard cap is 6"
 
 # The exact L1 user-facing proposal prompt (FR-4.1 / T-402).
 PROPOSE_PROMPT = "fix these? y/n"
@@ -125,7 +125,7 @@ def parse_args(argv: list[str]) -> SkillArgs:
 
     Raises :class:`ValueError` with the EXACT spec message when ``--poll-interval``
     is below 30 (T-111: "minimum is 30 seconds") or ``--max-rounds`` exceeds the
-    hard cap of 5 (T-102). ``--monitor`` choices are enforced by argparse (T-101).
+    hard cap of 6 (T-102). ``--monitor`` choices are enforced by argparse (T-101).
     """
     parser = build_arg_parser()
     ns = parser.parse_args(argv)


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of the changed constants not in the touched set (Grep, confirmed): src/superclaude/pr_submit/loop_guard.py:19-20 (own copies, Task 2); tests/pr_submit/test_skill_parse.py:40 and tests/pr_submit/test_conflict_e2e.py:560,643,809,824,936 (Tasks 9 and 12).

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
