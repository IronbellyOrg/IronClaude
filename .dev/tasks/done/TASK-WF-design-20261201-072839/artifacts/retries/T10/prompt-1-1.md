ed148f42efe5988ed270ab9dc15aaf47c3b013a9
Review one task for spec compliance.

Task brief: ## Task 10: Sync the dev copies and run the repository checks

Depends on: Task 9

Run `make sync-dev`, then `make verify-sync`, `make lint`, and `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks`; every new hit of the grep must be justified under the project rule on installed paths (none is expected). Run `uv run ruff format --check` on each Python file this plan changed. Run `uv run pytest -q -rA` on each of the five baseline files of Task 1 and on `tests/skills/test_launch_prompt_handoff.py`. Write the commands and their summary lines to `./artifacts/t10-checks.log`. Report any failure that is not caused by this plan; do not fix unrelated files.

Acceptance criteria (ids as written here):
T10.AC1: `make verify-sync` and `make lint` exit 0 and `./artifacts/t10-checks.log` records it.
T10.AC2: `git status --short -- src tests` lists changes only to the files this plan names (the template, `orca_worktree.py`, the contract, the skill file and the four test files, one of them new), and `git status --short` shows no path under `.claude/` as staged or tracked (the mirrors made by `make sync-dev` are ignored).
T10.AC3: All six test files pass, and no test id that passed in `./artifacts/t1-baseline.log` fails or is skipped.
Global constraints: - Plan A of the source is the design to build: the owner answered R7 (accept the scope cut) yes and R2 (ship the round renderer) yes in chat on 2026-12-01 (source section 8). The other rulings keep the spec's defaults.
- Every sentence of prompt text is normative in `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` (called "the spec"): section 5.1 (Secrets), 5.2 (the six `submit` steps), 5.2a (the Fixes or Refs sentence), 5.3 (the skill sentence) and section 6 (the `round` block). Copy the fenced text byte for byte. Add no wording of your own. Use plain punctuation: no em dashes and no en-dash ranges.
- Edit only files under `src/superclaude/` and `tests/`, apart from the files a task writes to its own `./artifacts/` folder. The `.claude/` copies are produced by `make sync-dev` and are never edited by hand.
- Do not change `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py` or `tests/issue_pipeline/test_brief.py` (source section 4.4 and test T18).
- No issue text may reach a prompt. The only slots are `<N>` and `<R>` everywhere, plus `<ROUND>` and `<PRS>` inside the `round` block only. The literal `<K>` in the `worktree` block of `launch-prompt.md` (line 27) is left untouched.
- Step 1 of the `submit` block (the `gh pr list --repo <R> --head <branch> --state all` step, line 39 today) stays byte-identical, so `test_pr425`, `test_st12` and its classification key keep their text.
- The `launch` subcommand of `orca_worktree.py` and the keep logic of `cmd_prompt` (lines 893-905) are not changed.
- Run Python and tests with `uv run`. This run makes no commit, no push and no pull request; the owner opens the pull request.
- Run the tasks in numeric order. A `Depends on:` line names only the minimum a task needs, not the order.
- Every line number in this plan is a line of the file as it is committed before Task 1. Once an earlier task has edited the same file, find the text, not the number: Task 2 moves the lines of `launch-prompt.md` below line 22 down by two, Task 7 moves the lines of `tests/skills/test_issue_protocol.py` below line 309 down by one, and Task 8 moves the lines of `orca_worktree.py` below line 853.
- If an acceptance check cannot be met without changing what a test asserts, or a baseline file or `make lint` is already red for a reason this plan did not cause, stop and report it in `./artifacts/`; never weaken a test to make a check pass.
Start sha: ed148f42efe5988ed270ab9dc15aaf47c3b013a9
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-design-20261201-072839/artifacts/t10-checks.log b/.dev/tasks/to-do/TASK-WF-design-20261201-072839/artifacts/t10-checks.log
new file mode 100644
index 000000000..abcc9e953
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261201-072839/artifacts/t10-checks.log
@@ -0,0 +1,63 @@
+$ make sync-dev
+✅ Sync complete.
+   Skills:    28 directories
+   Agents:    49 files
+   Commands:  36 files
+   Hooks:     18 files
+   Templates: 52 files
+rc=0
+$ make verify-sync
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+rc=0
+$ make lint
+  Errors:   0
+  Warnings: 4
+  ✅ PASS — architecture policy compliant (4 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+rc=0
+$ grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks   (hits now / hits in the committed tree / hit lines not in the committed tree)
+now=105 head=105
+new hit lines:
+end of new hit lines
+$ uv run ruff format --check tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py tests/skills/test_issue_protocol.py src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+5 files already formatted
+rc=0
+$ git status --short -- src tests
+ M src/superclaude/core/WORKER-CONTRACT.md
+ M src/superclaude/skills/sc-issue-protocol/SKILL.md
+ M src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+ M src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+ M tests/skills/test_issue_orca_worktree.py
+ M tests/skills/test_issue_protocol.py
+ M tests/skills/test_worker_contract.py
+?? tests/skills/test_launch_prompt_handoff.py
+$ git status --short (paths under .claude/ that are staged or tracked-modified)
+none
+$ uv run pytest -q -rA -p no:cacheprovider tests/skills/test_issue_protocol.py
+============================= 216 passed in 1.68s ==============================
+rc=0
+$ uv run pytest -q -rA -p no:cacheprovider tests/skills/test_issue_orca_worktree.py
+============================= 221 passed in 55.61s =============================
+rc=0
+$ uv run pytest -q -rA -p no:cacheprovider tests/skills/test_worker_contract.py
+============================= 819 passed in 1.96s ==============================
+rc=0
+$ uv run pytest -q -rA -p no:cacheprovider tests/issue_pipeline/test_brief.py
+============================== 75 passed in 1.48s ==============================
+rc=0
+$ uv run pytest -q -rA -p no:cacheprovider tests/skills/test_closeout_protocol.py
+======================= 244 passed in 136.58s (0:02:16) ========================
+rc=0
+$ uv run pytest -q -rA -p no:cacheprovider tests/skills/test_launch_prompt_handoff.py
+============================== 52 passed in 3.12s ==============================
+rc=0
+baseline passed ids: 1574; passed ids now: 1627
+baseline ids that no longer pass (missing, failed or skipped):
+end of list

Codegraph context
index_state: fresh
checked_at: 2026-12-01T07:57:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task changes no product file; it runs the repository checks and records them. The only new file is the task artifact ./artifacts/t10-checks.log under .dev/tasks/to-do/TASK-WF-design-20261201-072839/ (shown above as the diff). `make sync-dev` also refreshed the ignored mirrors under .claude/ (gitignored; not part of the delivery).
Verify from that log and by reading: (1) make verify-sync and make lint exit 0 (each followed by an rc line); (2) the `git status --short -- src tests` list holds only the files the plan names (the template launch-prompt.md, orca_worktree.py, WORKER-CONTRACT.md, SKILL.md and the four test files, one of them new) and no path under .claude/ is staged or tracked-modified; (3) all six test files pass (each pytest summary line and rc=0) and the list "baseline ids that no longer pass" is empty, where the baseline is ./artifacts/t1-baseline.log. The grep of `src/superclaude` in installed primitives reports the same count (105) now and in the committed tree and no new hit line.
Extra, not required by the task: ./artifacts/t10-wide-run.log may still be growing (a wider pytest run of tests/skills, tests/commands and tests/hooks started in the background); do not judge it.
To cross-check the file list yourself you may Read the plan's Constraints and the ledger-free evidence files named above; do not read any retries folder.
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
