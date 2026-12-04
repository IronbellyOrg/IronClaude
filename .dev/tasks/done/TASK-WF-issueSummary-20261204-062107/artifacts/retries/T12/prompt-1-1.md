fb6232847792a814eb2baa8c6c04f112e3789912
Review one task for spec compliance.

Task brief: ## Task 12: Fix every other pr_submit test that assumed the old default budget

Depends on: Task 1, Task 2

Run `uv run pytest tests/pr_submit -q` after Tasks 1 and 2. The tests that read `DEFAULT_MAX_ROUNDS` in `tests/pr_submit/test_conflict_e2e.py` (import at line 52, used at lines 560, 643, 809, 824 and 936, feeding `conflict_action` whose Tier 2 rule `max_rounds - round_counter < 2` is at `src/superclaude/pr_submit/conflicts.py:974`) are the known dependents. For any test in `tests/pr_submit/` that fails only because it assumed a default of 2, set `max_rounds=2` explicitly in that test, or change the expected value to match 4 when the test is about the default; do not change a production file to make a test pass. Tests that already pass an explicit `max_rounds` stay untouched.

Acceptance criteria (ids in source order):
- T12.AC1: `uv run pytest tests/pr_submit -q` passes with no skipped or deleted test.
- T12.AC2: `tests/pr_submit/test_conflict_e2e.py` still asserts the same action reasons (`tier1_sync`, `tier2_merge` and the sync push kinds) for its scenarios, and any edit there only pins the budget the scenario needs.
- T12.AC3: A Grep for `DEFAULT_MAX_ROUNDS == 2` and `hard cap` over `tests/pr_submit/` finds no assertion of the old numbers.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: fb6232847792a814eb2baa8c6c04f112e3789912
Diff against the start snapshot: 
--- NEW UNTRACKED FILE .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t12-pr_submit-tests.log (full contents) ---
$ PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider tests/pr_submit -q -rs
tests/pr_submit/test_validated_not_verified.py ...                       [ 99%]
tests/pr_submit/test_validation_gate.py .........                        [100%]

=========================== short test summary info ============================
SKIPPED [1] tests/pr_submit/test_conflicts_core.py:2786: only Python 3.10 has no tomllib
======================= 2261 passed, 1 skipped in 50.42s =======================

$ grep -rn "DEFAULT_MAX_ROUNDS == 2\|hard cap is 5\|hard cap 5\|max_rounds == 2" tests/pr_submit
(no match)

$ git diff --stat -- tests/pr_submit/test_conflict_e2e.py
(empty: file unchanged)


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task changed no product or test file. The task's own instruction is to edit a test only if it fails because it assumed a default of 2; the run found none, so no test was edited. The diff slot therefore shows only the new evidence log of the run (the one new file, .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t12-pr_submit-tests.log). The orchestrator also confirmed by git status that tests/pr_submit/test_conflict_e2e.py is unmodified (its DEFAULT_MAX_ROUNDS uses at lines 560, 643, 809, 824 and 936 now read 4 and the tests pass with the same asserted action reasons). The single skip in the log is a pre-existing conditional skip for Python 3.10 (tests/pr_submit/test_conflicts_core.py:2786, no tomllib); the run uses Python 3.11, and no test was skipped or deleted by this task.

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
