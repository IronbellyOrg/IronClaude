a22d719e85bf3df60ae0d8902287d9e5d5701343
Review one task for spec compliance.

Task brief: 
## Task 5: Document the flag in the pr-submit command file

Depends on: Task 1

Covers D19.6 row for `pr-submit.md`. In `src/superclaude/commands/pr-submit.md` add `[--frozen-head]` to the `argument-hint` (line 8), one Options table row after the `--merge-guard` row (line 55) stating that it takes no value, defaults off, caps the effective monitor at 1 and the conflict tier at 0, skips the plan gate and is typed with `--monitor 3` for a pull request whose head must not change, one item in the Activation context list (line 111), and one clause in the Boundaries "Will Not" paragraph (line 121) that it never edits or pushes when `--frozen-head` is set. Do not edit the existing Usage lines or the `status` enum.

Acceptance criteria:
- T5.AC1: `src/superclaude/commands/pr-submit.md` names `--frozen-head` in the argument hint, an Options row, the Activation context and the Will Not boundary, and contains one example of `--monitor 3 --frozen-head --head <branch> --base <branch>`.
- T5.AC2: `uv run pytest tests/pr_submit` (command-file pin tests such as those in `test_merge_guard_protocol.py` around lines 692 to 760) still passes with no change to an existing assertion.
Global constraints: 
## Constraints

- Scope is design section 19 (D19.1 to D19.6, with separable item PS-1b) and nothing else. Sources, in the order they were read: the closed design `.dev/designs/20261210-release-testing/design.md` section 19, section 12 items PS-1 and PS-1b, section 15 rows 26 and 27 (what was cut) and `summary.md` section 4, all in the release-testing-skill worktree; the brainstorm `.dev/brainstorms/20261210-release-testing/merged-requirements.md`; the pr-submit research `.dev/designs/20261210-release-testing/research/pr-submit.md` section 8 candidate A; the issue 1276 body, whose acceptance criteria name the 10 tests. Line numbers in the research are from 10 Dec and have moved; this plan uses the lines read in this checkout on 11 Dec.
- Do not re-add cut items: no hook that blocks a push, no replies or resolves on a frozen pull request, no rule keyed on a branch name, no new state or event that records a finding and opens a fix pull request. The clamp is a protocol rule the model follows, not a mechanical block.
- Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines.
- `src/superclaude/pr_submit/fsm.py` is the reference model that tests call; the model-run waves live in the skill prose. `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` must stay free of shell and version-control tokens (`test_tn50_core_pure_no_gh_git_tokens` stays green unchanged).
- No edit to `CLAUDE.md`, `docs/developer-guide/release-procedure.md` or any release-testing file. No run-log event, state or persisted field is added, so nothing records the flag for a resumed run.
- Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`. `.claude/` copies come from `make sync-dev` only and are never staged.
- The pull request is opened later by `/sc:pr-submit --monitor 3` (not frozen), targeting integration and naming issue 1276 in the body; no gate or validator file is touched, so no Generator-Constraint section is expected.
Start sha: a22d719e85bf3df60ae0d8902287d9e5d5701343
Diff against the start snapshot: 
diff --git a/src/superclaude/commands/pr-submit.md b/src/superclaude/commands/pr-submit.md
index 329071848..c26ff0be4 100644
--- a/src/superclaude/commands/pr-submit.md
+++ b/src/superclaude/commands/pr-submit.md
@@ -5,7 +5,7 @@ category: quality
 complexity: advanced
 mcp-servers: [litellm, auggie]
 personas: [analyzer, architect, security, qa, devops]
-argument-hint: "[--monitor {0,1,2,3}] [--max-rounds N≤6] [--poll-interval ≥30] [--timeout 600] [--silence-timeout 300] [--base <branch>] [--head <branch>] [--title ...] [--body ...] [--pr <N>] [--conflict-max-tier {0,1,2}] [--merge-guard {draft,off}] [--output-dir <dir>] [--resume <run-log.jsonl>]"
+argument-hint: "[--monitor {0,1,2,3}] [--max-rounds N≤6] [--poll-interval ≥30] [--timeout 600] [--silence-timeout 300] [--base <branch>] [--head <branch>] [--title ...] [--body ...] [--pr <N>] [--conflict-max-tier {0,1,2}] [--merge-guard {draft,off}] [--frozen-head] [--output-dir <dir>] [--resume <run-log.jsonl>]"
 version: "1.0"
 ---
 
@@ -36,6 +36,7 @@ Explicit only — two activation paths:
 /sc:pr-submit --monitor 1 --head feature/x                                 # arm + poll + propose (no edits)
 /sc:pr-submit --monitor 2 --head feature/x                                 # + fix locally, HALT before push
 /sc:pr-submit --monitor 3 --max-rounds 3 --head feature/x                  # full loop: fix→push→reply→resolve
+/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>    # review only: the PR head never changes
 /sc:pr-submit --resume <repo-root>/.dev/pr-monitor/pr-42-.../monitor-run-42.jsonl
 ```
 
@@ -53,6 +54,7 @@ Explicit only — two activation paths:
 | `--pr <N>` | — | Attach to an existing PR instead of opening one. |
 | `--conflict-max-tier {0,1,2}` | 0 | Highest merge-conflict tier to act on: 0 (default) detect and report only; 1 also regenerate a conflicted root `uv.lock` (Tier 1, opt-in because `uv lock` can run the PR's build code); 2 also resolve text conflicts by stated intent (Tier 2, off by default). Tier 3 always halts at L3. Tier 1 halts before `uv lock` when the merged `pyproject.toml` declares `build-system.backend-path`, a non-empty `project.dynamic`, or a path or editable `[tool.uv.sources]` entry. Conflict resolution and validation run the project's build and test code, so run pr-submit only on PRs from collaborators you trust with your credentials. |
 | `--merge-guard {draft,off}` | draft | Effective only at `--monitor 3`. `draft` holds the PR as a draft while a fix cycle runs and marks it ready again once the fix push is confirmed (see "Merge guard"); `off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. |
+| `--frozen-head` | off | For a PR whose head must not change (a promotion or release PR). Takes no value. Before any wave it caps the effective `--monitor` at 1 (0 stays 0) and forces `--conflict-max-tier` to 0, and it skips the Wave 0 plan gate. The run still polls both reviewers, verifies and diagnoses findings and waits for CI, but never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state; the report says the head is frozen and replaces "fix these? y/n". Type it with `--monitor 3` (the repo rule) and again with `--resume`. |
 | `--title` / `--body` | — | PR title / body. |
 | `--output-dir <dir>` | `.dev/pr-monitor/pr-<N>-<ts>/` | Run-log + artifacts dir. |
 | `--resume <jsonl>` | — | Reconstruct state from a write-ahead run-log. |
@@ -110,6 +112,7 @@ Pass the following context:
 
 - `--monitor` ordinal (0/1/2/3) and `--max-rounds` / `--poll-interval` / `--timeout` / `--silence-timeout` / `--conflict-max-tier` / `--merge-guard`.
 - PR context: `--base` / `--head` / `--title` / `--body`, or the existing PR number (`--pr <N>`).
+- `--frozen-head`, when typed (it takes no value).
 - `--output-dir` and `--resume` if supplied.
 
 Do NOT attempt to execute the monitor using only this command file. The deterministic decisions defer to the importable `superclaude.pr_submit` core; the orchestration, the attended poll loop, and `gh`/`git` I/O live in the protocol skill.
@@ -118,7 +121,7 @@ Do NOT attempt to execute the monitor using only this command file. The determin
 
 **Will:** open the PR on the resolved origin repo with `--repo <owner/repo>` pinned on every `gh` call (the pin is computed from origin, never bare); arm an in-session monitor at L1+ that handles the Augment and Codex reviews the same way (one poll snapshot, merged results, one fix commit per cycle, reply to and resolve every remediated, verified thread of either reviewer, one re-trigger comment per present reviewer); verify before remediating; respect the ordinal ceiling; after a clean review or `terminal_augment_no_response`, wait on PR checks (silence is wait-only, never claimed as `terminal_clean` for the review).
 
-**Will Not:** run headless / imply a daemon; push to an upstream parent remote or to the repo's default/protected branch; force-push; push any commit besides the cycle's one fix commit (it halts with `push_range_mismatch` instead, so unreviewed local commits are never published), except a conflict cycle's one merge commit, whose parents must be exactly the PR head and the recorded base tip (`merge_parent_ok`); rebase a published PR head (at L1+ the create path no longer rebases); emit `--depth quick --fix`; apply edits at L1 or push/reply at L2.
+**Will Not:** run headless / imply a daemon; push to an upstream parent remote or to the repo's default/protected branch; force-push; push any commit besides the cycle's one fix commit (it halts with `push_range_mismatch` instead, so unreviewed local commits are never published), except a conflict cycle's one merge commit, whose parents must be exactly the PR head and the recorded base tip (`merge_parent_ok`); rebase a published PR head (at L1+ the create path no longer rebases); emit `--depth quick --fix`; apply edits at L1 or push/reply at L2. With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value.
 
 ## Related Commands
 

Codegraph context
index_state: fresh (graph:unresolved: dependents below come from Grep and Read)
checked_at: 2026-12-11T20:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
projectPath: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: tests that read the command file are in tests/pr_submit/test_merge_guard_protocol.py (command section helpers near lines 692-760) and tests/pr_submit/test_static_grep.py; they all passed with the edit (./artifacts/t5-test.log:4). The command file has no plugin copy (plugins/superclaude has no pr-submit command); the dev copy under .claude/commands is produced by make sync-dev in Task 8 and is not staged. The numstat of the command file is 5 lines added and 2 changed lines (the argument-hint line and the Will Not paragraph, each edited by appending text): ./artifacts/t5-test.log:6.
Evidence log (package artifact, cite as ./artifacts/t5-test.log:<line>): /home/coder/workspaces/worktrees/IronClaude/release-frozen-head/.dev/tasks/to-do/TASK-WF-implementIssue12-20261211-192428/artifacts/t5-test.log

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
