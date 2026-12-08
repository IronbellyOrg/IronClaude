fdb4b39ce38432dd8d225a0d0166e92ca5df9b32
Review one task for spec compliance.

Task brief: ## Task 5: Update the loop-guard reference default and cap and keep the fallback reference unchanged

Depends on: Task 1

In `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md` change the sentence "Default 2, hard cap 5." (line 18) to "Default 4, hard cap 6." Keep the worked example of the `>=` gate (lines 24 to 26, "At `max_rounds=2` the counter reaches exactly 2 and exactly 2 pushes occur") but make clear it is an explicit-budget example. Do not edit `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md`: its clamp to one round (lines 43 to 46 and 63) is the oversized-PR decline fallback and stays independent of the default.

Acceptance criteria (ids in source order):
- T5.AC1: `refs/loop-guard.md` says "Default 4, hard cap 6." and a Grep for `Default 2` and `hard cap 5` over `src/superclaude/skills/sc-pr-submit-protocol/` finds nothing.
- T5.AC2: `refs/auggie-fallback.md` is byte-identical to its state before this plan, and the `effective_max_rounds := min(effective_max_rounds, 1)` clamp text in `refs/loop-guard.md` (line 50) is unchanged.
- T5.AC3: A Grep for `src/superclaude` over the three edited primitive files adds no new hit (the repository rule against hardcoded `src/superclaude/` paths in installed primitives).
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: fdb4b39ce38432dd8d225a0d0166e92ca5df9b32
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
index eaf5b1bfa..77b57cd9c 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
@@ -15,14 +15,14 @@ The loop-guard fence-post is the spec's named **P0 defect surface**: an off-by-o
 > **nowhere else** (not on inbound-review detection, diagnosis start, push emission, or validation
 > retry); monotonic — a counted re-review that later vanishes does NOT decrement; gate
 > `round_counter >= max_rounds ⇒ HALT_MAX_ROUNDS` evaluated before opening each fix cycle;
-> user-facing label = `round_counter + 1`; `max_rounds=N` → exactly N pushes. Default 2, hard cap 5.
+> user-facing label = `round_counter + 1`; `max_rounds=N` → exactly N pushes. Default 4, hard cap 6.
 
 Load-bearing consequences:
 
 - **The single increment site** is the `S5_AWAITING_REREVIEW → S2_CLASSIFY` edge, gated on
   `review_observed AND sha_attributed_to_our_push`. No other transition touches the counter.
-- **The gate uses `>=`** (INV-5), NOT `>`. At `max_rounds=2` the counter reaches exactly 2 and exactly
-  2 pushes occur (T-626 — the canonical off-by-one test).
+- **The gate uses `>=`** (INV-5), NOT `>`. With an explicit `max_rounds=2` (an example, not the default)
+  the counter reaches exactly 2 and exactly 2 pushes occur (T-626 — the canonical off-by-one test).
 - **Monotonic / irrevocable** (INV-4): a counted re-review that later vanishes does NOT decrement
   (T-VANISHED-MONO).
 - **User-facing label** = `round_counter + 1` (so the first cycle reads as "round 1").


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: the edited file is Markdown (not indexed). The orchestrator confirmed by git diff against HEAD that src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md has no change, and by Grep that no test pins the old sentence. Constants it must agree with: src/superclaude/pr_submit/fsm.py:32-33.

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
