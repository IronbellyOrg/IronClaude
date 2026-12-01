Final review of a whole /sc:implement package (the archive gate). You are an independent reviewer who did not produce this work. Do not trust the implementer's report.

Package root (so that `./artifacts/` tokens resolve): /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR2-20261201-045448
Plan (full, with its `## Constraints`): the package root, file TASK-WF-planSourceR2-20261201-045448.md
Ledger (full): the package root, file progress.md
Delivery files (read their current contents; these are the files the helper's print-state lists), all under /home/coder/workspaces/worktrees/IronClaude/issue-923:
- docs/reference/README.md
- docs/reference/complexity-evaluator-evaluation.md
- docs/reference/complexity-framework.md
- scripts/complexity_facts.py
- tests/complexity_facts/__init__.py
- tests/complexity_facts/test_complexity_facts.py
Evidence logs: the package's `./artifacts/` folder (facts.json, facts-notes.md, reference-bands.md, ledger.txt, factor-definitions.md, issue-inputs.json, scores.md and the others) and the retries folder `./artifacts/retries/` (every file in `T<id>/`: reviews, probes, repair files, notes, saved prompts, plus any file in `superseded-prompts/`). You may read all of them. The forbidden-read rule of the per-task review does not apply to you.
Codegraph run state from Wave 0 (read-only context; call codegraph only when index_state is fresh, otherwise use Grep and Read): index_state=fresh, checked_at=2026-12-01T05:01:53Z, worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-923, projectPath=/home/coder/workspaces/worktrees/IronClaude.

You may run read-only commands: Read, Grep, `sha256sum`, `git status`, `git diff`, `uv run pytest tests/complexity_facts tests/docs -q`, `uv run ruff check`, `uv run ruff format --check`, and read-only `gh issue view N --repo IronbellyOrg/IronClaude --json ...`. Do not write, change or stage any file, and make no other GitHub call.

What to verify, for every task T1 to T10:
1. Read the task's text and acceptance criteria in the plan. Check each criterion against the real current files and the logs. A per-task `evidence=` line number on a ledger line is only a pointer recorded when the task was reviewed; a later task can move it, so a moved line number alone is never `issues`.
2. `issues` when: a criterion is unmet at the end state; no evidence for it can be found in the current files or logs; a later change contradicts it; a plan `## Constraints` item is violated (check the Constraints list one by one, including: GitHub read-only, no change to the claim rubric, the Complexity field logic, any template or any file of issues 721, 898, 899, 930 and 921, no `.claude/` mirror staged, `.dev/tasks/` and `.dev/issues/923/` staged, the area rule as written); or a log cited on a task's latest `complete` line shows a failure at its outcome line.
3. Check the saved reviewer prompts `./artifacts/retries/T<id>/prompt-<k>-<j>.md` against the closed reviewer template of the protocol (the file ~/.claude/skills/sc-implement-protocol/refs/qa.md, section "Subagent prompt (when not inline)"): outside the seven slots the text must match; blank-line and trailing-whitespace differences do not count.
4. Notes files: for each `notes.md` entry the four checklist answers are the letters after `ac=...`. An entry whose answers are all `n` is never `issues`. An entry with a confirmed `y` is `issues`.
5. The blindness claims of Task 6: `./artifacts/ledger.txt` must show the reference-bands hash unchanged and the scores.md hash logged; `./artifacts/scores.md` must name no `pr` field in its `fields used` column and list the files the scorer read.
6. Also verify the end state: `uv run pytest tests/complexity_facts tests/docs -q` passes; the Labelled set table of docs/reference/complexity-framework.md agrees with `band` in scripts/complexity_facts.py; the framework document says that nothing is wired in; the evaluation document says that no live Jev call and no paid run happened.
7. This pass never rewrites per-task verdicts and is not a code-quality review. Never mark an unmet criterion as met.

Output format (return text only):
- First line: `FINAL: pass` or `FINAL: issues`.
- Then one line per task and criterion: `T<i>.AC<k>@<path>:<line> met` or `T<i>.AC<k> unmet: <reason>`, with a citation taken from the current files or logs.
- Then, for `issues`, one line per problem: `path:line` evidence and the reason. For `pass`, one line saying what you checked beyond the criteria and why you found nothing.
