c45a5dc560c44e75be1554231e49f9af0eb4b229
Review one task for spec compliance.

Task brief: 
## Task 4: Run the regression gate and the format gates

Depends on: Task 3

Run `make sync-dev` once (it writes only gitignored `.claude/` copies this worktree lacks), then `uv run pytest tests/core tests/skills tests/agents tests/hooks tests/audit tests/cli/reflect tests/unit/test_cli_install.py -q`, `uv run ruff check tests/core/test_project_claude_md_absolute_rules.py`, `uv run ruff format --check tests/core/test_project_claude_md_absolute_rules.py` and `make verify-sync`, each logged to a file under `./artifacts/`. The gate takes about 17 minutes; run the non-audit directories and `tests/audit` as two logged commands if a time limit requires it. Fix only failures caused by the three edited files.

Acceptance criteria:
- T4.AC1: The logs under `./artifacts/` show every gate command passing: the pytest outcome line of each log reports zero failed and zero errors, ruff check passes, ruff format --check reports the file already formatted, and `make verify-sync` reports all components in sync.
- T4.AC2: `git status` shows only `CLAUDE.md`, `docs/developer-guide/technical-architecture.md`, `tests/core/test_project_claude_md_absolute_rules.py` and this package, and no path under `.claude/`.
Global constraints: 
- Edit only `CLAUDE.md`, `docs/developer-guide/technical-architecture.md` and `tests/core/test_project_claude_md_absolute_rules.py`. No change under `src/superclaude`, `plugins`, `.claude` or any other test.
- Work on branch `ironbelly/issue-769-md1`, which is stacked on PR 1122 (that branch holds the test file and its pins). Do not merge, rebase onto anything else, or touch PR 1122's branch.
- Cut every part from the pre-trim text of CLAUDE.md, read with `git show HEAD:CLAUDE.md` before the first edit of CLAUDE.md; a part is the heading line up to, not including, the next line that starts with `## `, except the Required Commands block (below). Hash and compare every part after stripping its trailing newlines (`rstrip("\n")`), on both sides, so the blank line between parts never decides a pin.
- Keep byte-identical: the ABSOLUTE RULE sections on skill invocation, on `.claude/` contents, on `.dev/tasks/` and on the PR target (its Orca paragraph and the ban on Orca link flags `--issue` and `--pr` included), the hardcode rule text through its Rationale paragraph, the whole Git Workflow section (the integration branch text and the worktree subsection included), Project Structure, Development Workflow, Component Sync, Plugin Override and Key Documentation Files (except the one pointer line added to the last).
- Run Python only through `uv run`. Do not stage anything under `.claude/`. No live model run.
Start sha: c45a5dc560c44e75be1554231e49f9af0eb4b229
Diff against the start snapshot: 
Codegraph context: index_state=stale checked_at=2026-12-03T09:27:54Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b: this task changes no tracked file).

git diff against the start snapshot: empty for tracked files (this task only runs gates and writes logs).

Task-owned evidence files (full contents on disk):
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-sync-dev.log
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-lint.log
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-verify-sync.log
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-pytest-audit.log
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-pytest-rest.log
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-sync-dev.log:8:sync-dev rc=0
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-lint.log:2:All checks passed!
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-lint.log:4:1 file already formatted
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-verify-sync.log:212:✅ All components in sync.
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-verify-sync.log:213:rc=0
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-pytest-audit.log:108:======================= 1097 passed, 2 warnings in 4.21s =======================
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-pytest-audit.log:109:rc=0
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-pytest-rest.log:343:==== 10631 passed, 12 skipped, 2 xfailed, 5 warnings in 1036.36s (0:17:16) =====
.dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t4-pytest-rest.log:344:rc=0
git status --short outside .dev/tasks:
M  CLAUDE.md
M  docs/developer-guide/technical-architecture.md
M  tests/core/test_project_claude_md_absolute_rules.py
staged paths under .claude/: 0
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
