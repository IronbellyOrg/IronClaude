5972c115428e71b04e470ffa2f1204f8d5ad7be5
Review one task for spec compliance.

Task brief: Task 10: Run the live 10-helper acceptance check after install and record it. This task cannot be satisfied by unit tests and needs an interactive Orca session that can start tier-2 (GPT) general-purpose helpers and read their transcripts. Install through the normal path (`superclaude install`, which calls `install_user_setup` at `src/superclaude/cli/main.py:238`; use the forced update form at line 422 if an older installed `pragmatic.md` is kept), then confirm `~/.claude/output-styles/pragmatic-helper.md` is byte-identical to `src/superclaude/output-styles/pragmatic-helper.md` and that the installed `~/.claude/hooks/pragmatic-subagent.js` matches its source. From that session launch 10 tier-2 general-purpose helpers with plain briefs that each require saving a Markdown file (the issue's two brief shapes: save a review as `review.md`; save a diff analysis as `adversarial/diff-analysis.md`; never a name starting with REPORT, SUMMARY, FINDINGS or ANALYSIS). Write `./artifacts/live-acceptance-results.md` with one row per helper: brief, served model and how it was confirmed (the issue used the tool-call IDs of each helper), the saved path and whether the Write tool created it, and whether the transcript shows the helper style inline with no `Output too large` preview. Also note whether Claude Code lists `Pragmatic Helper` as a selectable output style (observation only). Fill every value from what was observed; if the session cannot launch tier-2 helpers or cannot read their transcripts, write the sheet with the rows empty and report this task as blocked, never completed.
AC ids:
- T10.AC1: `./artifacts/live-acceptance-results.md` has 10 rows, each with a confirmed tier-2 served model, a saved file created with the Write tool, and a transcript showing the helper style inline with no `Output too large` preview.
- T10.AC2: The file states the installed helper file and hook were checked against their sources before the run, with the command results.
- T10.AC3: No row is filled from reasoning or from the unit tests; a row without an observation is marked not observed and the task is reported blocked.
Notes for the reviewer: The executor of this run is an unattended `/sc:implement` session that was told to leave all changes in the working tree and cannot read helper transcripts or tool-call IDs; running `superclaude install` would change the user's real `~/.claude`, which the run was not asked to do, so it was not run. The executor therefore wrote the sheet with every row "not observed" and with the status BLOCKED, as the task text directs. The sheet is /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/live-acceptance-results.md (untracked; read it with the Read tool). Judge each AC from the file's actual content. For T10.AC2 and T10.AC3, re-run the read-only checks the sheet records (`cmp`, `jq` and `grep` on `~/.claude/output-styles/pragmatic-helper.md`, `~/.claude/hooks/pragmatic-subagent.js`, `~/.claude/settings.json` against the `src/` files; read-only, change nothing) and judge whether the recorded command results are what they print. Judge whether any row or sentence is filled from reasoning or from the unit tests. Do not modify any file, do not run `superclaude install`, and do not launch helpers.
Global constraints: Constraints of the plan: Out of scope: stripping Claude Code's note with CLAUDE_CODE_REMOVE_PROMPT_STRINGS, and renaming existing report files. Edit only under `src/`, `tests/`, `docs/` and `Makefile` (the sheet itself is a package artifact the task names). Sizes are counted in characters.
Start sha: 5972c115428e71b04e470ffa2f1204f8d5ad7be5
Diff against the start snapshot: nothing tracked changed. The task's only output is the new untracked file named above (read it in full; it did not exist at the start snapshot). Codegraph context: index_state: fresh, checked_at: 2026-12-11T16:39:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: none.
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
