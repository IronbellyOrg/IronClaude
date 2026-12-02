1b43781402a3fb90a3608563c575f72aecb048cb
Review one task for spec compliance.

Task brief: ## Task 6: Mirror the command, agent and skill into the plugin and run the local checks (rows M1 to M6)

Depends on: Task 1, Task 3, Task 4, Task 5

Create these six NEW files as byte-identical copies of the promoted source files (same `cp` and hash checks as Task 1; do not hand-edit them):
- `plugins/superclaude/commands/spec-panel-stoprule.md` from `src/superclaude/commands/spec-panel-stoprule.md` as edited by Task 3
- `plugins/superclaude/agents/finding-grader.md`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` (sha256 `dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61` checked again)
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`
Then run the local checks for the change set: `make sync-dev` followed by `make verify-sync`, `make lint`, and `uv run pytest` over the touched areas (`tests/skills/test_stoprule_script.py`, `tests/skills/test_spec_panel_stoprule.py`, `tests/skills/test_review_severity_rule.py`, `tests/skills/test_spec_panel_review_loop.py`, `tests/recommend/`, `tests/commands/`, `tests/core/`, `tests/cli/`), then the full `uv run pytest` once. Compare the full-suite failures with the same suite on `origin/integration` in a temporary checkout made with `T=$(mktemp -d)`; remove it with `rm -rf -- "${T:?}"`. A failure that exists only on this branch is fixed inside the 22 manifest paths or becomes a blocker; a failure that also exists on `origin/integration` is reported in the pull request body as pre-existing.

Acceptance criteria:
- `cmp` of each mirror file against its `src/superclaude/` source prints nothing.
- `make verify-sync` exits 0 and `make lint` exits 0; `git status --short --untracked-files=all` lists no path under `.claude/` as staged and no path outside the 22 manifest paths and `.dev/` (the `.dev/` folders are the plan package and `.dev/issues/877/`).
- All tests of the touched areas pass; the full-suite result and the list of pre-existing failures (if any) are written to `.dev/issues/877/stoprule-test-evidence.md` for the pull request body.
- `git add .dev/tasks` has been run (the package stays staged) and no file under `.claude/` is staged.
- `./artifacts/pr-body.md` states the accepted #520 conflict, its owner (the #549 plan owner) and the end condition "stoprule's report maps to `review-ledger/1`", and holds the pass counts of Task 2 and Task 4: `grep` of the file finds `review-ledger/1`, `#549`, `plan owner` and each pass count.

AC ids: Ti.ACk are the bullets under "Acceptance criteria:" of Task 6 in order: T6.AC1 is the first bullet, T6.AC2 the second, and so on.
Global constraints: 
- Scope is the 22 paths of the manifest and nothing else: rows 1 to 16 and mirror rows M1 to M6. Do not edit `src/superclaude/commands/spec-panel.md`, `plugins/superclaude/commands/spec-panel.md`, any Diffgate, Ledger, Ponytail or Armb file, or any other test or doc. A test that fails because of a file outside the rows is a hard blocker: write it to `.dev/issues/877/blocker.md` and stop; never mark a failing check invalid.
- The archive source prefix is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/` (written below as the archive). The command source is `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md`. Every NEW row: compare the source sha256 with the manifest value before copying, copy with `cp` (byte-identical), compare the target sha256 again after. A mismatch before the copy stops the task.
- Owner decisions already taken (findings, "Decisions asked of the owner", recommended answers): keep-and-commit with `stoprule.py` kept whole; the #520 conflict accepted with the #549 plan owner as owner and "stoprule's report maps to `review-ledger/1`" as end condition (write the statement to `./artifacts/pr-body.md` for use as the pull request body, in no frozen file); hard-gate text merged hunk by hunk, with the hard-gate part of hunk 4 not copied; design documents under `docs/designs/`; #877 merges before #734; the inherited `src/superclaude/examples/release-spec-template.md` path in the command stays as it is.
- Do not add `## Unattended mode`, `--unattended` or `--report-dir` anywhere (that is issue 734). The command keeps its one disclaimer line that the variant does not accept `--unattended`.
- Never stage anything under `.claude/` (output of `make sync-dev`, gitignored); stage `.dev/tasks`. Open nothing against the upstream repository; the pull request goes to `IronbellyOrg/IronClaude`, base `integration`.
- Findings in `findings.md` mark the installed copies under `~/.claude` as unreachable and accepted (R-1); the archive is the source for every row.
Start sha: 1b43781402a3fb90a3608563c575f72aecb048cb
Diff against the start snapshot: Task T6 created six new untracked files under plugins/superclaude/ (byte copies of the T1 and T3 sources, listed in ./artifacts/t6-checks.log:3-8) and ran the local checks. It changed no tracked file.
Task-owned evidence under /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/tasks/to-do/TASK-WF-promoteStoprules-20261201-203236/artifacts/ (cite as ./artifacts/<file>:<line>):
- t6-checks.log: cmp results (lines 3-8), rubric sha256 (line 10), git status --short --untracked-files=all outside .dev/ (lines 12-33, 22 paths), staged and untracked .claude/ paths (lines 35 and 37), pr-body greps (lines 45-49).
- t6-make.log: make sync-dev rc=0 (line 7), make verify-sync rc=0 (lines 20-21), make lint rc=0 (lines 34-38).
- t6-areas.log: touched-area run, "2 failed, 3333 passed, 5 skipped" (line 249); the 2 failures are in tests/cli/eval/test_claude_process_adapter.py.
- t6-full.log: full run, "3 failed, 29685 passed, 85 skipped, 2 xfailed" (line 1199).
- /home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/issues/877/stoprule-test-evidence.md: the full-suite result and the list of failures. All three failing tests also fail on a clean extract of the base commit (git archive HEAD), so they are pre-existing: two cannot import ruff as a module in the venv, one cannot git add .claude/settings.local.json in its scratch repo. None reads a stoprule file.
- pr-body.md: holds the #520 conflict statement, owner (#549 plan owner), end condition, and the pass counts.
The temporary base-commit extract was made with git archive into mktemp -d and removed with rm -rf -- "${T:?}".
Plan text to judge: the plan's Task 6 says "All tests of the touched areas pass" and, for a failure that also exists on the base, "is reported in the pull request body as pre-existing" and "A failure that exists only on this branch is fixed ... or becomes a blocker". The last bullet of the task asks for git add .dev/tasks to have been run: git diff --cached --name-only lists the .dev/tasks files.

Codegraph context
index_state: fresh
checked_at: 2026-12-01T20:40:20Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-877
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: no existing symbol changed (new files only).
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
