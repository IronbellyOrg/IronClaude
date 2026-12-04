65a68fc895b77c37aea72d0b1c6a903b8ee37d56
Review one task for spec compliance.

Task brief: 
## Task 4: Run the gates and report the size

Depends on: Task 3

Run `make sync-dev` once, then `uv run pytest tests/core tests/skills tests/agents tests/hooks tests/cli/reflect tests/unit/test_cli_install.py tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py -q`, then `uv run pytest tests/audit -q`, then the rest of the suite with `PYTHONDONTWRITEBYTECODE=1 uv run --with ruff pytest -q` and `--ignore` for every directory and file already run (so the two tests of `tests/cli/eval/test_claude_process_adapter.py` can import ruff), then `uv run ruff check`, `uv run ruff format --check tests/core/test_project_claude_md_absolute_rules.py` and `make verify-sync`, each logged under `./artifacts/` (the regression run and the rest run each take about 15 to 18 minutes and may run at the same time as separate background commands). If `make verify-sync` reports only a stale untracked file under the ignored `.claude/` that `src/` no longer has, remove that one file and run it again, and log the file name. Fix only failures caused by the three edited files. Record the final `CLAUDE.md` size and the saving against 22,046 and against the stage 1 start of 29,163 in `./artifacts/t4-size.log`.

Acceptance criteria:
- T4.AC1: The logs under `./artifacts/` show every gate command passing: zero failed and zero errors in each pytest outcome line, `ruff check` and the format check clean, `make verify-sync` reporting all components in sync.
- T4.AC2: `./artifacts/t4-size.log` states the real byte length of `CLAUDE.md` (the plan expected about 18,400) and the two savings.
- T4.AC3: `git status` shows only `CLAUDE.md`, `docs/developer-guide/technical-architecture.md`, `tests/core/test_project_claude_md_absolute_rules.py` and this package, with no path under `.claude/` staged.
Global constraints: 
- Edit only `CLAUDE.md`, `docs/developer-guide/technical-architecture.md` and `tests/core/test_project_claude_md_absolute_rules.py`. Nothing under `src/superclaude` or `.claude` changes, no other doc changes, and no other section of `CLAUDE.md` changes. No live model run.
- These stay byte-identical in `CLAUDE.md`: the title and preamble, `## 🐍 Python Environment Rules`, the five `## ABSOLUTE RULE:` sections, `## 🌿 Git Workflow` with the integration branch text, and its `### Parallel Development with Git Worktrees` subsection (the Orca paragraph and the ban on Orca link flags). The `HOW-WE-WORK.md` paragraph of Key Documentation Files stays byte for byte.
- Every existing test and pin in `tests/core/test_project_claude_md_absolute_rules.py` stays unchanged except the size ceiling.
- The original text of each replaced section is taken from `git show origin/integration:CLAUDE.md`, never from a working-tree copy that may already be edited. A section is its heading line to the line before the next `## ` heading, with trailing newlines stripped.
- Run Python only through `uv run`. Do not stage anything under `.claude/` (edit the three files, then `make sync-dev` if a gate needs it).
- Work on branch `ironbelly/issue-769-md2`, based on origin/integration.
Start sha: 65a68fc895b77c37aea72d0b1c6a903b8ee37d56
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T16:06:47Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b): none; this task changes no tracked file. It runs the gates and writes logs under .dev/tasks/to-do/TASK-WF-slice5OfIssue769-20261203-160435/artifacts/.
Package-relative paths: "./artifacts/<file>" in the task text means ".dev/tasks/to-do/TASK-WF-slice5OfIssue769-20261203-160435/artifacts/<file>" in the repository.
git diff against the start snapshot for tracked files outside .dev/tasks (empty means no tracked file changed by this task):
(end of tracked diff)

Evidence files (read from the repository under .dev/tasks/to-do/TASK-WF-slice5OfIssue769-20261203-160435/artifacts/):

--- t4-sync-dev.log
     1	✅ Sync complete.
     2	   Skills:    30 directories
     3	   Agents:    54 files
     4	   Commands:  38 files
     5	   Hooks:     20 files
     6	   Templates: 52 files
     7	sync-dev rc=0

--- t4-lint.log
     1	All checks passed!
     2	ruff check rc=0
     3	1 file already formatted
     4	ruff format rc=0

--- t4-verify-sync.log
     1	=== Commands ===
     2	=== Hooks ===
     3	=== Templates ===
     4	=== Installer Registration ===
     5	=== Hooks Cross-Consistency ===
     6	✅ All components in sync.
     7	rc=0

--- t4-size.log
     1	CLAUDE.md after stage 2: 18563 bytes (the plan expected about 18,400)
     2	saving against the stage 2 start (22,046 on origin/integration): 3483 bytes (15.7 percent)
     3	saving against the stage 1 start (29,163): 10600 bytes (36.3 percent)
     4	the hand-off's stage 2 target of about 17,400 would need cuts inside the pinned sections (the five ABSOLUTE RULE sections, Git Workflow and its worktree subsection hold 15,800 bytes together with the preamble and Python rules)

--- t4-git-status.log
     1	== git status --short outside .dev/tasks (the three delivery files)
     2	 M CLAUDE.md
     3	 M docs/developer-guide/technical-architecture.md
     4	 M tests/core/test_project_claude_md_absolute_rules.py
     5	== staged .claude paths (count)
     6	0

--- t4-pytest-regression.log (outcome lines; the full log is in the repository)
355:==== 11003 passed, 12 skipped, 2 xfailed, 5 warnings in 1106.61s (0:18:26) =====
356:rc=0

--- t4-pytest-audit.log (outcome lines; the full log is in the repository)
3:======================= 1097 passed, 2 warnings in 4.01s =======================
4:rc=0

--- t4-pytest-rest.log (outcome lines; the full log is in the repository)
791:========== 19689 passed, 58 skipped, 2 warnings in 903.68s (0:15:03) ===========
792:rc=0

--- note: the rest-of-suite run used uv run --with ruff (the venv python has no ruff module; two tests of tests/cli/eval/test_claude_process_adapter.py call python -m ruff), as the plan says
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
