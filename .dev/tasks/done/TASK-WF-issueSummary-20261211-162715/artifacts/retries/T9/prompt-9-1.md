ea4224628cd53fdb4810daa24e55638bc90d9b48
Review one task for spec compliance.

Task brief: Task 9: Update the manual hook checks that name the style file. Edit `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md`, the current hooks guide (its line 5 says it supersedes `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md`, which is a superseded record and is not edited). Step 2 says that the hook only reads `~/.claude/output-styles/pragmatic.md`; change it to `pragmatic-helper.md`, keep the first-line `PRAGMATIC MODE ACTIVE` check, and add one command and expected result that the `additionalContext` length is under 10,000 characters (for example `node ~/.claude/hooks/pragmatic-subagent.js | jq -r '.hookSpecificOutput.additionalContext | length'`). Step 10 expects a stderr path ending `pragmatic.md` (it appears twice in that message); change both to `pragmatic-helper.md`. Step 4 creates the stand-in style file and names it again in its expected result; both must become `pragmatic-helper.md`, because the hook reads only that file after Task 4 and Step 10 runs against that stand-in. Refresh the `(source: ...)` citations of Steps 2 and 10 to the line numbers of the changed hook and installer after Task 4 (read the files before citing).
AC ids:
- T9.AC1: `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md` names `pragmatic-helper.md` in Steps 2, 4 and 10, and `grep -n "pragmatic.md"` on it shows no statement that the hook reads or expects `pragmatic.md`.
- T9.AC2: Step 2 has the command and expected result for an `additionalContext` length under 10,000 characters.
- T9.AC3: Every `src/...:line` citation in Steps 2 and 10 points at a line that holds what the sentence says (checked by reading the cited range).
- T9.AC4: `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md` is unchanged.
Notes for the reviewer: Get the diff with `git diff ea4224628cd53fdb4810daa24e55638bc90d9b48 -- docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md` and `git status --short docs/testing/v5.0.0`. A whole-`docs/` diff shows a spurious "deletion" of the untracked file `docs/memory/reflect/deviation-patterns-issue-1273.md` (it is in the snapshot); ignore it. Disclosed addition: the implementer also changed the guide's line 5 (the "Supersedes" note), which said the Pragmatic hook had not changed since v5.0.0; after Task 4 that sentence is false, so one clause was changed to say the hook now reads `pragmatic-helper.md` instead of `pragmatic.md`. Judge whether that is a necessary accuracy correction of a statement Task 4 made false or an unrequested extra, and say so; it contains `pragmatic.md` in a sentence that says the hook no longer reads it. Check each `(source: ...)` citation in Steps 2 and 10 by reading the cited ranges in `src/superclaude/hooks/scripts/pragmatic-subagent.js` (lines 7-22) and `src/superclaude/cli/install_user_setup.py` (lines 205-220). The implementer's saved check run (grep output, cited lines, and a real run of the Step 2 commands against a throwaway HOME that printed `SubagentStart`, `PRAGMATIC MODE ACTIVE`, `7607`) is /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/t9-check.log (verify rather than trust it; you may rerun the same read-only commands in a throwaway HOME under /tmp with `mktemp -d`, removed afterwards, and never touch the real ~/.claude). Do not modify any file.
Global constraints: Constraints of the plan: Out of scope: stripping Claude Code's note with CLAUDE_CODE_REMOVE_PROMPT_STRINGS, and renaming existing report files. Edit only under `src/`, `tests/`, `docs/` and `Makefile`. The hook keeps its missing-file behaviour: no stdout, an explanatory stderr message, exit code 1.
Start sha: ea4224628cd53fdb4810daa24e55638bc90d9b48
Diff against the start snapshot: see the notes above: one tracked file changed, `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md` (5 changed lines: the line-5 clause; Step 2's command block and expected-result line; Step 4's stand-in file name and its expected-result sentence; Step 10's expected-result stderr paths). Codegraph context: index_state: fresh, checked_at: 2026-12-11T16:39:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: none (documentation only).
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
