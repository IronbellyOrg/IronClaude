# Codegraph grounding: issue 771 amendment A5

## Run state

- index_state: fresh (codegraph_status: 4886 files, 0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-03T08:42Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771-a5
- access mode: codegraph for callers and file outline; Grep and Read for text-only docs (codegraph does not index Markdown prose)

## Resolved symbols

- `SUBMIT_AUTHORIZED` (variable): `src/superclaude/cli/issue_pipeline/handoff.py:527`, read once at `handoff.py:622` inside `mark`.
- `mark` (function): `handoff.py:580`; the only production caller is `action` in `src/superclaude/cli/issue_pipeline/cli.py:300` (verb `handoff-mark`).
- Reason code `submit-not-authorized`: `handoff.py:57` (closed reason list) and `handoff.py:623`.

## Dependents

Tests that pin the old value or the refusal (must change):
- `tests/issue_pipeline/test_handoff.py:816` (`SUBMIT_AUTHORIZED is False`), `:820-830` (reservation refused), `:833-840` (patches True; becomes the default).
- `tests/issue_pipeline/test_handoff_cli.py:224-240` (`handoff-mark` of a `full-submit` record returns `blocked` / `submit-not-authorized`).
- `tests/skills/test_issue_handoff_agreement.py:105-110` and `:167-178` (H3 sentence "`full-submit` is refused here, before `adopt-create`" and the mutation sentence that quotes "stays refused until the owner approves amendment A5").
- `tests/skills/test_worker_contract.py:4823` (phrase "so this notice and the merge check stay dormant").

Text that says A5 is waiting or that full-submit is refused (must change):
- `src/superclaude/core/WORKER-CONTRACT.md:300`, `:402` (H3), `:421` (Saved number and notice, last sentence).
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:125`, `:183` (two places on that line).
- `src/superclaude/commands/issue.md:16`.
- `docs/designs/issue-closeout-coordinator-route.md:26` (F12), `:39`, `:79`, `:92`, `:129`.
- `docs/designs/sc-issue-claim-pipeline-flag.md:474`.

Unaffected (checked): `brief.py` (builds a full-submit brief without the switch), `orca_worktree.py` (no refusal of `--submit` beyond `--submit needs --level full`), `launch-level-guard.sh` (already handles level FS), `templates/launch-prompt.md` (the `submit` block and the `result` block already make the agent write `pull_request:`), tests of other levels.

## Pre-check

10 tasks checked. Every named file exists and every listed dependent (4 test files, 3 contract lines, claim.md, issue.md, 2 design docs) is named by a task. Callers of `mark` other than `cli.py` `action` are tests that use levels other than full-submit (`test_handoff_concurrency.py`, `test_handoff_crash.py`) and are unaffected. Unnamed dependents: none found.
