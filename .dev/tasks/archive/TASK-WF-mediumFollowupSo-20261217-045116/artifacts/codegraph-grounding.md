# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 4917 files, 0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-17T04:52Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- access: mcp
- tokens: none

## Resolved symbols

The source changes Markdown text (the skill's `SKILL.md` and `refs/`, one command file, the user guide and the design page). The only code-level dependents are two tests that read that text, resolved with Grep and Read (codegraph indexes no Markdown):

- `tests/commands/test_iteration_clickup_command.py` lines 234 to 241: the parity of the command's Will and Will Not bullets with the skill's Will Do and Will Not Do.
- `tests/skills/test_iteration_clickup_protocol.py`: `REQUIRED_HEADINGS` (line 46) and the file-table and error-table checks of `SKILL.md`.
- `tests/skills/test_iteration_clickup_return_contract.py` pins the driver's contract, not the text of `refs/return-contract.md`.

## Dependents

- A change to the Will Do or Will Not Do text of `SKILL.md` must be copied word for word into `## Boundaries` of `src/superclaude/commands/iteration-clickup.md` (parity test above).
- `make sync-dev` copies `src/` to `.claude/`; `make verify-sync` compares them.
- No other test reads `docs/designs/sc-iteration-clickup.md` text for the names being deleted: checked with a search for the three test file names in `tests/` (to be repeated in the pre-check).

## Pre-check

Checked with Glob, Grep and Read (the files are Markdown, which codegraph does not index): every file the five tasks name exists (SKILL.md, the three refs, the command, the user guide, the design page, the four tests, `scripts/lib/state.py`, the result file); `## 12. Medium follow-up` exists once in the result file; `## The parts of preview.md` exists once in `refs/preview.md`; the three test names the design page must lose appear 13 times on it and in no test, source or other doc; no test file contains `probe-delete`; no file under `refs/` says "wave 13". Dependents no task names: none found. Count: 5 tasks, 13 files, 0 unresolved.
