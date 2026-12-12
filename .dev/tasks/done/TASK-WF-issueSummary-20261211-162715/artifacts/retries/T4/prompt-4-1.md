9a2b903a4eece6ff43182a921dfdb6b1da528f26
Review one task for spec compliance.

Task brief: Task 4: Make pragmatic-subagent.js send the helper style. Edit `src/superclaude/hooks/scripts/pragmatic-subagent.js`: change `stylePath` (line 7) to `path.join(os.homedir(), '.claude', 'output-styles', 'pragmatic-helper.md')`. Leave everything else as it is: the frontmatter strip (line 11), the `PRAGMATIC MODE ACTIVE\n\n` header (line 15), the single JSON write to stdout, and the `catch` block that writes `Failed to load Pragmatic instructions from <path>: <message>` to stderr and exits 1 (lines 19-22), so a missing file still gives no stdout, an explanatory stderr message and exit 1. Update the comment at `src/superclaude/cli/install_hooks.py:66-67` so it names `~/.claude/output-styles/pragmatic-helper.md`; the `_FRESHNESS_SCRIPTS` entry at line 68 and the SubagentStart registration in `src/superclaude/hooks/hooks.json` (lines 159-178) stay unchanged.
AC ids:
- T4.AC1: With a HOME that holds the output of `install_output_styles`, `node src/superclaude/hooks/scripts/pragmatic-subagent.js` prints one JSON object whose `hookSpecificOutput.hookEventName` is `SubagentStart` and whose `additionalContext` starts with `PRAGMATIC MODE ACTIVE` followed by the helper text, and is under 10,000 characters.
- T4.AC2: With a HOME that holds only `pragmatic.md` (no helper file), the same command prints nothing on stdout, prints a message naming `pragmatic-helper.md` on stderr and exits 1.
- T4.AC3: `uv run pytest tests/cli/test_install_hooks.py -v` still passes (it uses a stub script and the unchanged `_FRESHNESS_SCRIPTS` list).
Notes for the reviewer: Use `git diff 9a2b903a4eece6ff43182a921dfdb6b1da528f26 -- src/superclaude/hooks/scripts/pragmatic-subagent.js src/superclaude/cli/install_hooks.py src/superclaude/hooks/hooks.json` for the diff; do not diff all of `src/`, because two earlier tasks' new files (`src/superclaude/cli/pragmatic_helper.py`, `src/superclaude/output-styles/pragmatic-helper.md`) are untracked, are present in the snapshot, and show as spurious deletions in a whole-`src/` diff. Re-run the AC checks yourself in a throwaway HOME under /tmp (create it with mktemp -d, populate it with `uv run python -c "import pathlib,sys; from superclaude.cli.install_user_setup import install_output_styles; install_output_styles(home=pathlib.Path(sys.argv[1]))" <dir>`, run the script with `HOME=<dir>`, with PYTHONDONTWRITEBYTECODE=1, and remove the directory afterwards); never touch the real ~/.claude. The implementer's saved run is /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/t4-check.log; verify rather than trust it. Q2b: dependents of the hook script outside the touched files are `src/superclaude/hooks/hooks.json` (registration, command line only, unchanged) and `src/superclaude/cli/install_hooks.py` (touched); docs that quote the old file name are other tasks' scope (Task 9) or not required by this task's AC.
Global constraints: Constraints of the plan: Out of scope: stripping Claude Code's note with CLAUDE_CODE_REMOVE_PROMPT_STRINGS, and renaming existing report files. The hook keeps its missing-file behaviour: no stdout, an explanatory stderr message, exit code 1. Sizes are counted in characters (`len()` of the decoded text). Edit only under `src/`, `tests/`, `docs/` and `Makefile`; `.claude/output-styles/` is a gitignored mirror, never staged. Do not change wording of `pragmatic.md` other than adding the paragraph and the marker lines.
Start sha: 9a2b903a4eece6ff43182a921dfdb6b1da528f26
Diff against the start snapshot: see the notes above: two tracked files changed, one line each, `src/superclaude/hooks/scripts/pragmatic-subagent.js` (line 7: `'pragmatic.md'` became `'pragmatic-helper.md'`) and `src/superclaude/cli/install_hooks.py` (line 67 comment: `~/.claude/output-styles/pragmatic.md` became `~/.claude/output-styles/pragmatic-helper.md`). Codegraph context: index_state: fresh, checked_at: 2026-12-11T16:39:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273. Call codegraph only when index_state: fresh, never to widen scope.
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
