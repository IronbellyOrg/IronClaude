# Pull request draft for the C9 handoff rules (written by the implement run; not opened)

This file is a draft. No pull request was opened and nothing was pushed. The owner opens the pull request with `/sc:pr-submit --monitor 3` after reading this text.

## Suggested title

feat(issue-protocol): add the C9 handoff rules to the launch prompt

## Suggested body

### What this changes

The prompt a launched agent reads (`templates/launch-prompt.md`, rendered by `scripts/orca_worktree.py`) now carries these rules:

- A `Secrets:` line in the `common` block: never print, log, commit or write a credential; name the file that holds one. The same line sits in the brief template of `WORKER-CONTRACT.md` (section 5), and a test pins the two equal.
- The `submit` block is six steps: the existing pull-request check, a regression gate that fails closed (no commit and no push when a check fails or cannot run; result outcome `failed` or `blocked`), a step that names the issue on one line of the pull request body (the `Fixes` form only when every acceptance criterion is delivered, otherwise `Refs`), the commit, a push that never uses `--force` or `--force-with-lease`, and `/sc:pr-submit --monitor 3`.
- A `round` block for hand-back rounds, rendered by `prompt --round N --prior-pr P` (repeatable). It names `.dev/issues/<N>/remaining.md` by a fixed path, never quotes issue text, and tells the agent that the pull requests of earlier rounds do not stop step 1. `render_prompt` validates the round and the prior pull requests with fixed refusal details (`bad round`, `bad prior pull requests`) that never repeat the input.
- One sentence in the Wave 8 paragraph of `SKILL.md`: no script checks whether the body says `Fixes` or `Refs`.
- Golden tests for every sentence and for the block order, and two edited classification keys for the renumbered `git commit` and `git push` steps.

### Changed files

- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`
- `src/superclaude/core/WORKER-CONTRACT.md`
- `src/superclaude/skills/sc-issue-protocol/SKILL.md`
- `tests/skills/test_launch_prompt_handoff.py` (new)
- `tests/skills/test_issue_orca_worktree.py`
- `tests/skills/test_issue_protocol.py`
- `tests/skills/test_worker_contract.py`

### Issue link

Refs IronbellyOrg/IronClaude#790

### Limits (read before merging)

- The sentences reach only `--pipeline full --submit` runs. A pull request that a person opens by typing `/sc:pr-submit` gets none of them, so this change does not close the wrong-close hazard on that route.
- No script checks the choice between the `Fixes` form and the `Refs` form. The agent that writes the body decides, and a wrong `Fixes` still closes the issue when the pull request merges into the default branch.
- The text tests prove that each sentence is present in the rendered prompt and in the right order. They do not prove that an agent obeys it.
- The gate output is saved under `.dev/issues/<N>/` and can hold a secret before anyone avoids copying it; a redactor belongs to #802 (text hygiene and secrets).

### Release note

Agents that were already launched keep the prompt they were started with (the keep rule of `cmd_prompt`). The new rules reach only a newly rendered launch.

### Closeout evidence

Closeout already reports `already_closed` for an issue that GitHub closed at merge: `tests/skills/test_closeout_protocol.py`, test `test_issue_closed_is_already_final_and_never_closed_twice` (it expects `how="already_closed"`). This change touches no closeout code.

### Deferred items

- #792 (Coordinator C11, the `worker_done` message): the gate result as a field of that message. Until then a failed gate shows only as `outcome: failed` in the three-line result file.
- #733 (unattended mode for `/sc:implement`): the spec names it as the first issue that gives the level-none brief a caller, so a gate and a `Secrets:` line for that brief belong there. The brief is not changed here.
- #799 (Coordinator C18, hand-back rounds): the round loop, the round cap, the re-approval before round 2 or more, and the launch side (`already_launched`, `stale_prompt`, the launch text). The round prompt is written to its own file (`launch-prompt-round-<ROUND>.md`) so the keep rule does not apply; a launch from that file is #799's work.
- A new issue for the closeout audit (a done-check on an issue that GitHub closed from a `Fixes` line), pending owner ruling R4. Not filed by this run.

### Rulings still open, with the defaults used

The owner answered R7 (accept the scope cut) and R2 (ship the round renderer) with yes in chat on 2026-12-01. The others keep the spec's defaults until the owner rules:

- R1: no nine headings as text; block order plus the mapping in the spec.
- R3: wiring `brief.build` to a coordinator verb is not part of this change.
- R4: the closeout audit is deferred and stated here.
- R6: the gate is a judgment sentence (the commands the repository's `Makefile`, `CLAUDE.md` or `README` names), not one fixed command per repository.
- R8: accept that this change covers the `--submit` route only (see the limits).
- R9: a distinct round file per round; the launch side is #799's.
- R10: the round index is not capped in the renderer; #799's loop refuses a round above its hand-back maximum plus one.
- R11: no gate exemption for documentation-only runs.

### Verification

`make verify-sync` and `make lint` pass. The five test files of the plan plus the new file pass (1627 tests; the 1574 that passed before this change still pass). `.claude/` mirrors were refreshed by `make sync-dev` and are not staged.
