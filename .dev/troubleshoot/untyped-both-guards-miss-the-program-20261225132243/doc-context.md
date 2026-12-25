# Documentation Context Card

**Generated**: 2026-12-25T13:26:44Z
**Wave**: 1.5
**Scope**: src/superclaude/hooks/scripts

## Release context

- **Release**: None found under `.dev/releases/`. The governing documents are the guard's design notes and one unreviewed draft plan.
- **Artifacts**: /home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/designs/issue-pipeline-guard-g2.md, /home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/designs/sc-issue-launch-level-hook.md, /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/to-do/TASK-FIX-launch-guard-orca-names-20261111-235205/TASK-FIX-launch-guard-orca-names-20261111-235205.md
- **Summary**: A governed session may send or ask only with no `--to`, `--run`, `--environment` or `--pairing-code`; every other Orca word stays blocked. A draft plan of 2026-11-11 asks that both hooks treat `orca-ide` like `orca` without widening to unrelated names. The claim-time check rejects an installed guard that lacks the current version line.
- **Confidence**: 0.8

## Architectural docs consulted

- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` — verdict: `current` — records the `orca-ide` gap as a DEFECT of the launch guard (owner-confirmed 2026-11-11, not fixed) and a "documented ceiling" of the worktree gate; states guard version 6 at line 230.
- `docs/designs/sc-issue-launch-level-hook.md` — verdict: `current` — guard design; names only `orca`; says "the guard does not tell quoted text from commands" (line 266); its version text (line 36) is one behind the code.
- `docs/designs/issue-pipeline-guard-g2.md` — verdict: `current` — the send/ask address rule (line 34); calls the guard a security control whose changes need an independent review.
- `docs/designs/issue-pipeline-guard-g2-no-to.md` — verdict: `current` — no `--to` at all; fails closed.
- `docs/developer-guide/branch-protection.md` — verdict: `current` — line 133 states guard version 6.
- `docs/developer-guide/release-pipeline.md` — verdict: `current` — line 56 states guard version 6.
- `docs/testing/v6.4.0/sysop/E06-launch-level-guard.md`, `E07-orca-worker-hooks.md` — verdict: `current` — dated test records of v6.4.0 that state version 6 and the `orca-ide` pass-through as observed then.
- `docs/testing/master-51f0c9a1/post-release-report.md` — verdict: `unknown` — lists the `orca-ide` hole in the worktree hook as a product defect to fix.

> CAUTION: docs/testing/master-51f0c9a1/post-release-report.md is unknown per the Section 2 currency check; treat its claims as advisory, not authoritative.

## Restrictions / decisions that constrain the fix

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

## Re-frame signals

- The documents side with the report: the technical reference records the `orca-ide` gap as a defect, not as intended behaviour, so a code change is the right remedy.
- No document states what a quoted message may hold; the refusal of the quoted-message send is an accident of the name test, but the owner's order makes it a rule to keep.
- A version change touches more places than the scripts: three documents state version 6 and one design note already lags at 5.
