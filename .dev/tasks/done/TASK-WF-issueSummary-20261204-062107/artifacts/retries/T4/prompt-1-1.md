270c85a73a2f9697d3c9245509beaa1b02982ac4
Review one task for spec compliance.

Task brief: ## Task 4: Update the protocol skill option bounds

Depends on: Task 1

In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` change the `--max-rounds` row of the inputs table (line 235) from "No (default 2, hard cap 5)" and "Reject `> 5`" to "No (default 4, hard cap 6)" and "Reject `> 6`". Read the other round statements in the file (lines 85, 262, 270, 308 to 312) and change only a statement that names the old default or cap; the invariants `push_count <= max_rounds + 1`, `rereview_request_count <= max_rounds` and "HALT at `round_counter >= max_rounds`" are expressed in terms of `max_rounds` and stay as written.

Acceptance criteria (ids in source order):
- T4.AC1: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` states default 4, hard cap 6 and "Reject `> 6`" on the `--max-rounds` row, and a Grep for `hard cap 5` and ``Reject `> 5` `` over the file finds nothing.
- T4.AC2: The pinned wording that `tests/skills/test_worker_contract.py` and the pr-submit protocol tests under `tests/pr_submit/` (for example `test_merge_guard_protocol.py` and `test_conflict_sync_protocol.py`) read from this file is unchanged, so those tests still pass.
- T4.AC3: The monitor ordinal text (L0 to L3, default 3) is unchanged.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: 270c85a73a2f9697d3c9245509beaa1b02982ac4
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
index d4d8fdb83..d6950afd5 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
@@ -232,7 +232,7 @@ Existing grounding rejects a null current line; it cannot authorize an automatic
 |-------|----------|-------|
 | `--monitor {0,1,2,3}` | No (defaults to 3) | The autonomy ceiling. Explicit 0 = open PR only (byte-identical to today). |
 | PR context (`--head`, `--base`, `--title`, `--body`) OR an existing PR number (`--pr <N>`) | Yes | To open or attach to the PR. |
-| `--max-rounds` | No (default 2, hard cap 5) | Reject `> 5`. |
+| `--max-rounds` | No (default 4, hard cap 6) | Reject `> 6`. |
 | `--poll-interval` | No (default 30) | Reject `< 30` with "minimum is 30 seconds". |
 | `--timeout` | No (default 600s) | Wall-clock since entering wait. The observed CI matrix has run longer than 600s: for a CI wait, pass a `--timeout` that covers the full check run. No indefinite wait. |
 | `--silence-timeout` | No (default 300s) | No-Augment-activity window. Reject `< 30`. Clamped to `--timeout`. L3 may re-request once. |


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: the edited file is Markdown (not indexed). Dependents by Grep: tests that read this skill text (tests/skills/test_worker_contract.py, tests/pr_submit/test_merge_guard_protocol.py, tests/pr_submit/test_conflict_sync_protocol.py), run as an extra by the orchestrator. Constants it must agree with: src/superclaude/pr_submit/fsm.py:32-33,45.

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
