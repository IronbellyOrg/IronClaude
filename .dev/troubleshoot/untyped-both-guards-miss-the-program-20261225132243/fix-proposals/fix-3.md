# Fix 3: keep today's send/ask check untouched and add a second independent check for the other name

## Problem statement

Two shell guards that run before every tool call in a governed Claude Code session recognise the Orca program only by the base name `orca`. The program is also installed as `orca-ide`, and calls under that name pass both guards.

- Launch guard `src/superclaude/hooks/scripts/launch-level-guard.sh:600`: the case label `orca)` is the only place that classifies an Orca word.
- Same file `:645`: the pattern for a send or ask on the raw command demands `orca` as the program word.
- Worktree guard `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145`: `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0 }`.

Owner's limit: the fix may not make any command allowed that either guard refuses today. `orca-ide orchestration send --body "orca orchestration send"` is refused today and must stay refused. A plain `orca-ide orchestration send` or `ask` is allowed today and should stay allowed.

## Proposed change

Launch guard:
- `:600`: label becomes `orca | orca-ide)`.
- `:628`: a send or ask word sets `LL_SA=1` for `orca` (as today) and a new flag for `orca-ide`.
- `:643-678`: today's block stays byte for byte. The block is then run a second time for the `orca-ide` flag with the name `orca-ide` in the pattern (as a loop over the flagged names, or a copy). The command is refused when the pattern of any flagged name fails.

Worktree guard: as in fix 2, the condition at `:145` becomes `b == "orca" || b ~ /^\$/ || (b == "orca-ide" && !isorca[o])`.

Version line 6 becomes 7 with its pins, as in fix 2.

Why nothing refused becomes allowed: today's check runs untouched, so it adds `ESCAPE` exactly as today; the second check and the label can only add classes.

## Evidence

- Captured exit codes of the real scripts (tier1-observation.md Runs 1 and 2).
- This variant was not run. Its launch guard behaviour differs from fix 2 in one family of commands: a send under one name whose quoted text holds a send or ask under the other name is refused in both directions. `orca orchestration send --body "use orca-ide orchestration send"` is allowed today (Run 1) and would become refused.

## Risks

- It refuses a message that is allowed today and that fix 2 keeps allowed, with no gain in safety: when the `orca` pattern passes, the whole command is already proven to be one send of plain words and quoted strings with no expansion.
- The block of about 35 lines is duplicated or re-indented into a loop, a larger diff in a security script and more to review.
- The same new refusals as fix 2 for any command naming `orca-ide`.
- Installed guards at version 6 block governed launches until reinstalled.

## Test plan

- As fix 2, except that `orca ... --body "use orca-ide orchestration send"` is expected refused.
- The timing tests must be re-run, because the raw check may run twice.

## Documented constraints to honor

### Restrictions / decisions that constrain the fix

- `src/superclaude/hooks/scripts/launch-level-guard.sh:648` (send/ask check) — "# shortcut: 8192 bytes and 64 arguments at most, so the check ends inside the hook's 5 s limit; raise only with a timing test."
- `src/superclaude/hooks/scripts/launch-level-guard.sh:535` (Bash/Monitor branch) — "# substitution runs over the text (fact T5); one sed and four tr." (pinned by `tests/hooks/test_launch_level_guard.py:2192`)
- `src/superclaude/hooks/scripts/launch-level-guard.sh:641` (send/ask check) — "# a segment), so the raw command must be one orca send|ask call of plain words and quoted"
- `src/superclaude/hooks/scripts/launch-level-guard.sh:540` (normalise block) — "# >>> normalise (NM1a to NM7; the tests run this block on its own)"
- `src/superclaude/hooks/scripts/launch-level-guard.sh:10` (version stamp) — "# launch-level-guard-version: 6" (pinned at `tests/hooks/test_launch_level_guard.py:4930`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`, `tests/skills/test_issue_orca_worktree.py:2496`)
- `tests/hooks/test_launch_level_guard.py:4929` (plugin copy) — "assert mirror.read_text() == HOOK.read_text()"
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:11` (worktree guard contract) — "#   allow -> exit 0; block -> one message on stderr + exit 2; never exit 1."
- `tests/hooks/test_require_orca_worktree_agent.py:133` (refusal text) — "assert result.stderr.decode() == BLOCK_MESSAGE"
- `tests/hooks/test_launch_level_guard_worker.py:105` (time limit) — "assert time.monotonic() - started < 3"
- Owner's order for this issue (relayed in the brief, 2026-12-25): the fix may not make any command allowed that either guard refuses today.

### Re-frame signals

- The documents side with the report: the technical reference records the `orca-ide` gap as a defect, not as intended behaviour, so a code change is the right remedy.
- No document states what a quoted message may hold; the refusal of the quoted-message send is an accident of the name test, but the owner's order makes it a rule to keep.
- A version change touches more places than the scripts: three documents state version 6 and one design note already lags at 5.
