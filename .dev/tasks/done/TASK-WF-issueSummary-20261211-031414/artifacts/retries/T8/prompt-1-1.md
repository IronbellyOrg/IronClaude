a3f3f82de87663f07466cbfe5cda2cc9e3c5ff64
Review one task for spec compliance.

Task brief: Task 8: Copy the changed skill files to the plugin mirror and run the issue checks. Copy exactly the changed files from `src/superclaude/skills/sc-closeout-protocol/` to `plugins/superclaude/skills/sc-closeout-protocol/`: `SKILL.md`, `refs/settle.md` and `scripts/settle.sh` (use `cp -p` so the executable bit of settle.sh stays). The command mirror `plugins/superclaude/commands/closeout.md` needs no edit because `src/superclaude/commands/closeout.md` does not change. Then run `make sync-dev` to regenerate the gitignored project `.claude/` mirror, and run the acceptance commands from the issue.
Acceptance criteria:
T8.AC1: `diff -r src/superclaude/skills/sc-closeout-protocol plugins/superclaude/skills/sc-closeout-protocol` prints nothing and `diff src/superclaude/commands/closeout.md plugins/superclaude/commands/closeout.md` prints nothing.
T8.AC2: `make lint` exits 0.
T8.AC3: `make verify-sync` exits 0 (run after `make sync-dev`).
T8.AC4: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py` exits 0; if a failure is unrelated to closeout, report it with its test name instead of changing it, and compare with the same command on the default branch before calling it pre-existing.
T8.AC5: `git status --short` shows changes only under `src/superclaude/skills/sc-closeout-protocol/`, `plugins/superclaude/skills/sc-closeout-protocol/`, `docs/designs/sc-closeout.md`, `tests/skills/test_closeout_protocol.py` and `.dev/`; nothing under the project `.claude/` folder is staged.
Global constraints: Documentation and test wording only. Do not move, add or remove any code line of settle.sh; only its header comment (lines 1 to 39) may change. Execution order, status tokens, output lines and exit codes stay as they are. Leave the entry step untouched: its code in settle.sh, its tests, the design section 5.3 and the `entry_command_failed` and `surface_absent` sentences belong to issue 1088. Author every change under `src/`, `docs/` and `tests/`, then copy the three changed skill files to `plugins/superclaude/skills/sc-closeout-protocol/`; the project `.claude/` folder is generated and never edited by hand. Keep the escalation table format exact: `settle.sh check` reads rows shaped `| <item> | `<why>` | <sentence> |`, expects 18 tokens in refs/settle.md, and no sentence row may hold an em dash or an en dash. Preserve the later closeout changes (multi-commit and reopen handling, the credential-shaped-text refusal and the criteria-source rules). Plain English, no em or en dashes, no secret printed or written, in every text this plan adds.
Start sha: a3f3f82de87663f07466cbfe5cda2cc9e3c5ff64
Diff against the start snapshot: The step changed three files in the plugin mirror and nothing in the source tree: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md, plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md and plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh were overwritten with `cp -p` from the files of the same name under src/superclaude/skills/sc-closeout-protocol/ (the source files hold the changes of Tasks 1 to 3 and Task 6, already reviewed). The command mirror was not touched. Because the copies are byte copies of the source files, the diff of each plugin file equals the diff of its source file, which earlier tasks showed in full; the reviewer should compare the files directly (Read or Grep both trees) rather than rely on a printed diff.

Results recorded in the package (the logs are real command output saved by the orchestrator):
- ./artifacts/t8-checks.log: `make sync-dev` printed "Sync complete."; `make lint` printed the architecture summary (Errors 0, Warnings 5, PASS) and "All checks passed!" from ruff, then `rc_lint=0`; `make verify-sync` printed "All components in sync." then `rc_verify=0`.
- ./artifacts/t8-pytest.log: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py` printed "1594 passed" and `rc=0`.
- Before the checks, `diff -r src/superclaude/skills/sc-closeout-protocol plugins/superclaude/skills/sc-closeout-protocol` printed nothing, and `diff src/superclaude/commands/closeout.md plugins/superclaude/commands/closeout.md` printed nothing; the plugin settle.sh is still executable.
- `git status --short` after the checks listed as modified: docs/designs/sc-closeout.md, the three plugin files, the three source files and tests/skills/test_closeout_protocol.py; untracked: .dev/issues/1053/, .dev/reflect/pre-issueSummary-20261211024633/, .dev/tasks/archive/TASK-WF-issueSummary-20261211-024117/, .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031414/. `git diff --cached` printed nothing (nothing staged).

Codegraph context: index_state=fresh checked_at=2026-12-11T03:18:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1053 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1053. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (Markdown and a shell script are not indexed): the dependents of the plugin files are tests/commands/test_closeout_command.py (byte equality of the plugin tree with the source tree) and the plugin build script; no other dependents.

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
