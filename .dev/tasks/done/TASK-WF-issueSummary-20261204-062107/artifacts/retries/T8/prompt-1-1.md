3d5e6ae6950f4bc8975bc5b7c5e12127639565d6
Review one task for spec compliance.

Task brief: ## Task 8: Mark the v5.0.0 release checks as historical without rewriting their results

Depends on: Task 1

`docs/testing/v5.0.0/user/D07-pr-submit.md` (lines 19, 21, 36, 44, 57, 64, 216 to 226, 320) and the D07 row of `docs/testing/v5.0.0/README.md` (line 41) record the v5.0.0 behavior: default 2, hard cap 5, `--max-rounds 6` refused. Leave every step, command and expected result as recorded. Add one short note near the top of `docs/testing/v5.0.0/user/D07-pr-submit.md` saying that its expected values describe the v5.0.0 release and that later releases use a default of 4 and a hard cap of 6 (issue 1102), so a re-run against a newer install must use the new values.

Acceptance criteria (ids in source order):
- T8.AC1: `git diff` of `docs/testing/v5.0.0/user/D07-pr-submit.md` shows only the added note, and `git diff` of `docs/testing/v5.0.0/README.md` shows no change.
- T8.AC2: The added note names the old values (default 2, cap 5) and the new values (default 4, cap 6) and the issue number 1102.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: 3d5e6ae6950f4bc8975bc5b7c5e12127639565d6
Diff against the start snapshot: diff --git a/docs/testing/v5.0.0/user/D07-pr-submit.md b/docs/testing/v5.0.0/user/D07-pr-submit.md
index ba17501d1..d0d615f47 100644
--- a/docs/testing/v5.0.0/user/D07-pr-submit.md
+++ b/docs/testing/v5.0.0/user/D07-pr-submit.md
@@ -1,5 +1,7 @@
 # E2E Test Guide — `/sc:pr-submit` (`5.0.0`)
 
+> **Historical values (issue 1102).** The expected values in this guide describe the v5.0.0 release: `--max-rounds` default 2 and hard cap 5. Later releases use a default of 4 and a hard cap of 6, so a re-run against a newer install must use the new values.
+
 - **Capability:** `/sc:pr-submit` opens a PR on the repository of your `origin` remote, or attaches to one with `--pr <N>`, and at `--monitor 1` to `3` (default 3) watches the Augment and Codex reviews: level 1 proposes fixes only, level 2 fixes locally and stops before pushing, level 3 fixes, pushes one commit per cycle, replies to and resolves the fixed threads and asks each reviewer to look again. It refuses a checkout that is not the PR head (`pr_head_mismatch`) and a `--max-rounds` above 5; `--yes` was removed in 5.0.0.
 - **Audience:** end user
 - **Source of truth:** `src/superclaude/commands/pr-submit.md:8,25-58,66,85`; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:77,212-230,236-248,267-277,279-291,303-327`; `src/superclaude/pr_submit/fsm.py:30-41,76-78,111-126,528-600`; `src/superclaude/pr_submit/reviewers.py:63-70`; `src/superclaude/pr_submit/run_log.py:81-82,303-313`; `src/superclaude/pr_submit/models.py:43,61,68-82,89`; `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md:29,34`, `refs/review-retrigger.md:3-7`, `refs/state-machine.md:32,45,95-104`, `refs/loop-guard.md:69-83`; `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-augment-review.sh:8,18`, `poll-ci-checks.sh:18,30`, `retrigger-review.sh:23,41`; `CHANGELOG.md:47-54,206-217,223`; `docs/releases/v5.0.0.md:234`; repository `CLAUDE.md:64,66`


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: the edited file is Markdown (not indexed). The orchestrator ran a git diff of docs/testing/v5.0.0/README.md against HEAD: no change. Other readers of this guide: none found by Grep outside docs/testing/v5.0.0/.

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
