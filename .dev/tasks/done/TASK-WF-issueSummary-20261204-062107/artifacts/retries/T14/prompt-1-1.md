2192a787efb4fa6f12cfb8750328fcea27e3d16a
Review one task for spec compliance.

Task brief: ## Task 14: Run a disposable fork PR through four default repair rounds and record the evidence

Depends on: Task 13

Before the PR is opened, in the live session launched from this worktree, Read, read only, the command file and the protocol skill in both places the session may load them: the user-level copies `~/.claude/commands/sc/pr-submit.md` and `~/.claude/skills/sc-pr-submit-protocol/SKILL.md`, and the worktree copies under `.claude/commands/sc/` and `.claude/skills/sc-pr-submit-protocol/` that Task 13 synchronized. Do not run `superclaude install` or edit any copy outside the worktree. Confirm each copy says default 4 and hard cap 6, and record each copy read and the line read. If either user-level copy still says default 2 and hard cap 5, write `outcome: blocked` with the reason (a copy the session may load still says default 2 and hard cap 5; updating a user-level copy is outside this plan) and do not open the PR.

On a disposable branch, open a PR against the fork with `/sc:pr-submit --monitor 3` and no `--max-rounds` flag, with the repository named explicitly as `IronbellyOrg/IronClaude` on every `gh` call, so the run uses the new default of 4. Arrange sequential, distinct, verifiable review findings from the configured reviewers (Augment and Codex) so that each pushed fix is followed by an attributed re-review with a new finding, until a fourth fix push lands, then a clean re-review or the default budget ends the run. Do not use `--max-rounds`, do not merge, and close the disposable PR afterward. Write the record to `./artifacts/live-run.md`: the PR URL (it must be under `https://github.com/IronbellyOrg/IronClaude/pull/`), the branch, the exact command line, the run-log path, the sequence of fix commits and pushes with their SHAs, the final `status` value (`terminal_clean` or `terminal_max_rounds`), `round_counter`, `push_count` and the reviewers' `present`/`absent`/`incomplete` states. If a reviewer is unavailable or no fourth attributable finding can be obtained, write `outcome: blocked` with the reason and what was observed, and never describe it as a pass; do not confuse missing reviewer activity with the oversized-PR decline clamp. After the record is written, stage it with `git add .dev/tasks`, also when the outcome is `blocked`. This PR is evidence only; the feature PR is submitted separately by the implementation stage (see Constraints).

Acceptance criteria (ids in source order):
- T14.AC1: `./artifacts/live-run.md` exists and records `outcome: succeeded` only if the run log shows four fix pushes (`push_count >= 4`, `round_counter == 4` or a clean exit after the fourth) with no `--max-rounds` override in the recorded command; otherwise it records `outcome: blocked` with the reason.
- T14.AC2: The recorded PR URL is on `IronbellyOrg/IronClaude`, the PR is closed and not merged, and nothing was pushed to `master`, `main` or the upstream repository.
- T14.AC3: The record states the final `status` and the reviewer states exactly as the run reported them.
- T14.AC4: The record names each copy read before the PR was opened (the user-level `~/.claude/commands/sc/pr-submit.md` and `~/.claude/skills/sc-pr-submit-protocol/SKILL.md` and the worktree copies) and the line read in each; if either user-level copy shows 2 and 5, the record is `outcome: blocked` and no PR was opened.
- T14.AC5: The record is staged (`git add .dev/tasks`) after it is written, whatever the outcome.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: 2192a787efb4fa6f12cfb8750328fcea27e3d16a
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/live-run.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/live-run.md
new file mode 100644
index 000000000..5d457f66d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/live-run.md
@@ -0,0 +1,30 @@
+# Live run record, Task 14 (issue 1102)
+
+outcome: blocked
+
+reason: a copy the session may load still says default 2 and hard cap 5; updating a user-level copy is outside this plan. No disposable PR was opened, so no fourth repair push was attempted, and nothing was run through `/sc:pr-submit`.
+
+## Copies read before any PR (read only, nothing edited, `superclaude install` not run)
+
+| Copy | Line read | Says |
+|---|---|---|
+| user-level command `~/.claude/commands/sc/pr-submit.md` | line 8 (`argument-hint`) and line 47 | `--max-rounds N≤5`; `\| --max-rounds N \| 2 \| Remediation cycles; hard cap 5 (reject >5). \|` (old: default 2, hard cap 5) |
+| user-level skill `~/.claude/skills/sc-pr-submit-protocol/SKILL.md` | line 235 | ``\| `--max-rounds` \| No (default 2, hard cap 5) \| Reject `> 5`. \|`` (old: default 2, hard cap 5) |
+| worktree command `.claude/commands/sc/pr-submit.md` (made by `make sync-dev`, gitignored) | line 8 and line 47 | `--max-rounds N≤6`; `\| --max-rounds N \| 4 \| Remediation cycles; hard cap 6 (reject >6). \|` (new) |
+| worktree skill `.claude/skills/sc-pr-submit-protocol/SKILL.md` (made by `make sync-dev`, gitignored) | line 235 | ``\| `--max-rounds` \| No (default 4, hard cap 6) \| Reject `> 6`. \|`` (new) |
+
+Both user-level copies still say default 2 and hard cap 5, so the plan's rule for Task 14 applies: write `outcome: blocked` and do not open the PR.
+
+## What was observed
+
+- Repository copies (`src/superclaude/`) say default 4 and hard cap 6, and the code agrees (`fsm.py:32-33,45`; `loop_guard.py:19-20`). The regression tests pass (`./t12-pr_submit-tests.log:7`, `./t13-test.log:25`).
+- A session launched from this worktree loads the user-level copies first (`CLAUDE.md:96`: skills read `~/.claude/skills/` before `.claude/skills/`), so a live run today would still use default 2 and cap 5 and could not show a fourth repair round without `--max-rounds`.
+- No reviewer activity was observed because no PR was opened. This is not the oversized-PR decline clamp and says nothing about reviewer availability.
+
+## Not recorded (not run)
+
+PR URL, branch, command line, run-log path, fix commits and pushes, final `status`, `round_counter`, `push_count` and reviewer states: none exist, because no run happened. Nothing was pushed to `master`, `main` or the upstream repository, and no PR was merged.
+
+## To unblock
+
+Update the two user-level copies (run `superclaude install` from this branch, or copy the two files by hand), confirm both show default 4 and hard cap 6, then run Task 14 again with `/sc:pr-submit --monitor 3` on a disposable branch and no `--max-rounds` flag.


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task writes one evidence file only (the diff slot) and runs no code. Facts the orchestrator confirmed by read-only commands: line 8 and line 47 of the user-level command copy and line 235 of the user-level skill copy still read N≤5 / default 2 / hard cap 5 / Reject > 5; the same lines of the worktree copies read N≤6 / default 4 / hard cap 6 / Reject > 6. The user-level copies are outside this plan and were not edited. No pull request was opened and no gh call was made by this task; the task text says this exact case ends as outcome: blocked with no PR. Task 14's own first paragraph requires the blocked record before any PR is opened.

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
