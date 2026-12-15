2e5e7e12d1c6496bd5ba26fc67c5b73c8e7aa636
Review one task for spec compliance.

Task brief: ## Task 3: Document --worktree in the command file

Edit `src/superclaude/commands/pr-submit.md`: add `[--worktree <path>]` to the `argument-hint` (keep `[--frozen-head]` in it), add a `| `--worktree <path>` | current folder | ... |` row to the Options table, add `--worktree` to the Activation list of context passed to the protocol, and extend the first `**STOP**` paragraph of Required Input with the new halt (`worktree_invalid`: the path is not a worktree of the same repository). The option text says: the whole run (every git step, the validation commands, the plan gate and the script starts) acts on that folder; the head binding compares that folder's branch and commit with the pull request head and still halts with `pr_head_mismatch`; the run log and the output directory stay in the folder the command was started from; the option is for a coordinator running for a branch checked out elsewhere; type it again with `--resume`. Add one usage example line with `--pr <N> --worktree <path>`. Under `**Will Not:**` add that a run with `--worktree` never runs a git, make or uv command in any other folder.

Acceptance criteria:
- `tests/pr_submit/test_static_grep.py::test_frozen_head_is_named_in_command_skill_and_state_machine_ref` and `::test_skill_binds_checkout_and_push_target_to_pr_head` still pass (they read the hint, an Options row, the Activation list and the `**Will Not:**` line of this file).
- The hint, an Options row, the Activation list and the `**Will Not:**` line each contain `--worktree`.

AC ids: T3.AC1 = `tests/pr_submit/test_static_grep.py::test_frozen_head_is_named_in_command_skill_and_state_machine_ref` and `::test_skill_binds_checkout_and_push_target_to_pr_head` still pass (they read the hint, an Options row, the Activation list and the `**Will Not:**` line of this file).; T3.AC2 = The hint, an Options row, the Activation list and the `**Will Not:**` line each contain `--worktree`.
Global constraints: ## Constraints

- Allowed files only: `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/pr_submit/**`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/pr_submit/**`, `tests/skills/test_worker_contract.py`. No `plugins/superclaude/` copy of any of these exists, so there is nothing to mirror. Keep the whole diff under 800 changed lines.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` or `src/superclaude/pr_submit/merge_guard.py`: the open work for issue 1047 (branch `ironbelly/issue-1047-guard`) changes both. If a change to either seems unavoidable, stop and report it instead of editing.
- Never relax the head binding: `pr_head_ok`, `pr_branch_ok`, the Wave 0 head binding and the Wave 6 pre-push head guard keep their rules; only the folder they read changes.
- A supervised worker's brief keeps "Outward actions: none" and `/sc:pr-submit` stays off workers; only the coordinator's O3 wording changes.
- The core files `src/superclaude/pr_submit/fsm.py` and the refs in the core-pure set of `tests/pr_submit/test_static_grep.py` must hold no `git` or `gh` token, in code or docstrings.
- Existing byte-exact pins in `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` must keep passing: add text, do not reword the pinned sentences. The one other change allowed in `tests/skills/test_worker_contract.py` besides Task 7's O3 row is re-keying a whole-line `WRITE_VERB_CLASSIFICATION` entry for a line this plan edits, or adding a `never-worker` entry for an unavoidable new line (Task 4) (M-2).
- Run and edit everything from this worktree. Do not stage anything under `.claude/` or `.dev/issues/`.
Start sha: 2e5e7e12d1c6496bd5ba26fc67c5b73c8e7aa636
Diff against the start snapshot: diff --git a/src/superclaude/commands/pr-submit.md b/src/superclaude/commands/pr-submit.md
index 4438a4ef2..56f45e7f9 100644
--- a/src/superclaude/commands/pr-submit.md
+++ b/src/superclaude/commands/pr-submit.md
@@ -5,7 +5,7 @@ category: quality
 complexity: advanced
 mcp-servers: [litellm, auggie]
 personas: [analyzer, architect, security, qa, devops]
-argument-hint: "[--monitor {0,1,2,3}] [--max-rounds N≤6] [--poll-interval ≥30] [--timeout 600] [--silence-timeout 300] [--base <branch>] [--head <branch>] [--title ...] [--body ...] [--pr <N>] [--conflict-max-tier {0,1,2}] [--merge-guard {draft,off}] [--frozen-head] [--output-dir <dir>] [--resume <run-log.jsonl>]"
+argument-hint: "[--monitor {0,1,2,3}] [--max-rounds N≤6] [--poll-interval ≥30] [--timeout 600] [--silence-timeout 300] [--base <branch>] [--head <branch>] [--title ...] [--body ...] [--pr <N>] [--conflict-max-tier {0,1,2}] [--merge-guard {draft,off}] [--frozen-head] [--worktree <path>] [--output-dir <dir>] [--resume <run-log.jsonl>]"
 version: "1.0"
 ---
 
@@ -25,7 +25,7 @@ Explicit only — two activation paths:
 | `--monitor {0,1,2,3}` | No (default 3) | The autonomy ceiling on a single FSM. Explicit 0 = open PR only (byte-identical to today). |
 | PR context (`--head`/`--base`/`--title`/`--body`) OR an existing PR number (`--pr <N>`) | Yes | To open or attach to the PR. |
 
-**STOP** if `--monitor >= 1` and the PR cannot be confirmed on the resolved target repo (origin's `owner/repo`, parsed from `git remote get-url origin`), or if your checkout is not the PR's head branch and commit (`pr_head_mismatch`; do not close the PR, follow the recovery steps in the HALT message).
+**STOP** if `--monitor >= 1` and the PR cannot be confirmed on the resolved target repo (origin's `owner/repo`, parsed from `git remote get-url origin`), or if your checkout is not the PR's head branch and commit (`pr_head_mismatch`; do not close the PR, follow the recovery steps in the HALT message). With `--worktree <path>`, **STOP** also when the path is not a worktree of the same repository (`worktree_invalid`; nothing is created or touched).
 
 **STOP** if `--monitor >= 1` and the CI-wait preflight fails: `gh pr checks --repo <owner/repo> --help` must list `--json`, and the runtime must import `superclaude.pr_submit.ci`. The skill's CI-wait preflight is authoritative.
 
@@ -37,6 +37,7 @@ Explicit only — two activation paths:
 /sc:pr-submit --monitor 2 --head feature/x                                 # + fix locally, HALT before push
 /sc:pr-submit --monitor 3 --max-rounds 3 --head feature/x                  # full loop: fix→push→reply→resolve
 /sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>    # review only: the PR head never changes
+/sc:pr-submit --monitor 3 --pr <N> --worktree <path>                       # coordinator: the PR branch is checked out in another worktree
 /sc:pr-submit --resume <repo-root>/.dev/pr-monitor/pr-42-.../monitor-run-42.jsonl
 ```
 
@@ -55,6 +56,7 @@ Explicit only — two activation paths:
 | `--conflict-max-tier {0,1,2}` | 0 | Highest merge-conflict tier to act on: 0 (default) detect and report only; 1 also regenerate a conflicted root `uv.lock` (Tier 1, opt-in because `uv lock` can run the PR's build code); 2 also resolve text conflicts by stated intent (Tier 2, off by default). Tier 3 always halts at L3. Tier 1 halts before `uv lock` when the merged `pyproject.toml` declares `build-system.backend-path`, a non-empty `project.dynamic`, or a path or editable `[tool.uv.sources]` entry. Conflict resolution and validation run the project's build and test code, so run pr-submit only on PRs from collaborators you trust with your credentials. |
 | `--merge-guard {draft,off}` | draft | Effective only at `--monitor 3`. `draft` holds the PR as a draft from create or attach until the verified final decision, then marks it ready once (see "Merge guard"); `off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. |
 | `--frozen-head` | off | For a PR whose head must not change (a promotion or release PR). Takes no value. Before any wave it caps the effective `--monitor` at 1 (0 stays 0) and forces `--conflict-max-tier` to 0, and it skips the Wave 0 plan gate. The run still polls both reviewers, verifies and diagnoses findings, and waits for CI only when the review outcome arms the CI wait (a run that ends proposed with verified findings does not), but never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state; the report says the head is frozen and replaces "fix these? y/n". Type it with `--monitor 3` (the repo rule) and again with `--resume`. |
+| `--worktree <path>` | current folder | For a coordinator running for a branch that is checked out in another worktree of the same repository. The whole run (every git step, the validation commands, the plan gate and the script starts) acts on that folder. The head binding compares that folder's branch and commit with the pull request head and still halts with `pr_head_mismatch`. The run log and the output directory stay in the folder the command was started from. A path that is not a worktree of the same repository halts with `worktree_invalid`. Type it again with `--resume`. |
 | `--title` / `--body` | — | PR title / body. |
 | `--output-dir <dir>` | `.dev/pr-monitor/pr-<N>-<ts>/` | Run-log + artifacts dir. |
 | `--resume <jsonl>` | — | Reconstruct state from a write-ahead run-log. |
@@ -113,6 +115,7 @@ Pass the following context:
 - `--monitor` ordinal (0/1/2/3) and `--max-rounds` / `--poll-interval` / `--timeout` / `--silence-timeout` / `--conflict-max-tier` / `--merge-guard`.
 - PR context: `--base` / `--head` / `--title` / `--body`, or the existing PR number (`--pr <N>`).
 - `--frozen-head`, when typed (it takes no value).
+- `--worktree <path>`, when typed (type it again with `--resume`).
 - `--output-dir` and `--resume` if supplied.
 
 Do NOT attempt to execute the monitor using only this command file. The deterministic decisions defer to the importable `superclaude.pr_submit` core; the orchestration, the attended poll loop, and `gh`/`git` I/O live in the protocol skill.
@@ -121,7 +124,7 @@ Do NOT attempt to execute the monitor using only this command file. The determin
 
 **Will:** open the PR on the resolved origin repo with `--repo <owner/repo>` pinned on every `gh` call (the pin is computed from origin, never bare); arm an in-session monitor at L1+ that handles the Augment and Codex reviews the same way (one poll snapshot, merged results, one fix commit per cycle, reply to and resolve every remediated, verified thread of either reviewer, one re-trigger comment per present reviewer); verify before remediating; respect the ordinal ceiling; after a clean review or `terminal_augment_no_response`, wait on PR checks (silence is wait-only, never claimed as `terminal_clean` for the review).
 
-**Will Not:** run headless / imply a daemon; push to an upstream parent remote or to the repo's default/protected branch; force-push; push any commit besides the cycle's one fix commit (it halts with `push_range_mismatch` instead, so unreviewed local commits are never published), except a conflict cycle's one merge commit, whose parents must be exactly the PR head and the recorded base tip (`merge_parent_ok`); rebase a published PR head (at L1+ the create path no longer rebases); emit `--depth quick --fix`; apply edits at L1 or push/reply at L2. With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value.
+**Will Not:** run headless / imply a daemon; push to an upstream parent remote or to the repo's default/protected branch; force-push; push any commit besides the cycle's one fix commit (it halts with `push_range_mismatch` instead, so unreviewed local commits are never published), except a conflict cycle's one merge commit, whose parents must be exactly the PR head and the recorded base tip (`merge_parent_ok`); rebase a published PR head (at L1+ the create path no longer rebases); emit `--depth quick --fix`; apply edits at L1 or push/reply at L2. With `--frozen-head`, never edit, commit, push, reply, resolve, re-trigger a reviewer or toggle draft state, at any `--monitor` value. A run with `--worktree` never runs a git, make or uv command in any other folder.
 
 ## Related Commands
 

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
