review: 2 of 4

# Plan review 2 (reflect-reviewer, TASK-WF-issueSummary-20261227-065643)

Verdict: FAIL. blocking 4, medium 2, note 2.

- F1 Blocking (Safety): registered as `python3 <file>`, a missing file exits 2 and so blocks every session's Bash, Read, Grep and Glob. Anchor: "run as `python3 \"$HOME/.claude/hooks/coordinator-project-guard.py\"`". Fix: the registered command allows the call when the file is absent; test it.
- F2 Blocking (Safety): `$(...)` and backticks inside double quotes are not read, so `out="$(orca worktree rm --worktree <foreign>)"` and the same for `gh issue` pass. Anchor: "quoted text kept as one word". Fix: judge commands inside substitutions within double quotes; test it.
- F3 Blocking (Safety): `gh api` `--field` and `--raw-field` are not listed as writes. Anchor: "or `-f`/`-F`/`--input` with no method".
- F4 Blocking (Safety): `gh issue new`, the alias of `create`, is not listed. Anchor: "`gh issue` `create`, `comment`".
- F5 Medium: `~/.claude/history.jsonl` holds every project's typed prompts and is neither refused nor listed as a gap.
- F6 Medium: `"$ORCA_CLI_COMMAND"` is how the repo names the Orca program (src/superclaude/cli/sweep/probes.py:350-351); it is not read.
- F7 Note: one foreign recorded working folder makes a whole own log folder foreign.
- F8 Note: no test ties the guard's copy of the WC-18 question to the contract text.
