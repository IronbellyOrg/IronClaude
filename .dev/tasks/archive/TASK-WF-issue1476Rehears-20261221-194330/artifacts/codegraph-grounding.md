# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 5509 files, 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-21T19:43Z
- worktree_root: the issue-1476 worktree of this checkout
- access mode: MCP tools; this run is a run plan over shell scripts and skill text, so Grep and Read gave the evidence

## Resolved symbols

- `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` lines 9 and 29 name `IronbellyOrg/IronClaude` (origin check, candidate lookup).
- `src/superclaude/skills/sc-release-protocol/scripts/release.sh` line 37 `REPO="IronbellyOrg/IronClaude"` and line 735 `gh pr merge ... --repo IronbellyOrg/IronClaude`; `src/superclaude/skills/sc-release-protocol/SKILL.md` line 11 names it too. The resume table calls `release.sh state`, which reads `$REPO`.
- `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:205` reads the repository from `git remote get-url origin`: no swap needed there.
- `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:367` prints `WAITING needs_approval` unless `reviewDecision` is `APPROVED`.
- `docs/testing/release/rehearsal.md` is pinned by `tests/skills/test_release_testing_step_files.py` (about lines 560 to 1000, including `rehearsal_problems`).
- Watch points W1 to W6 are defined only in the spec `SPEC-RELEASE-PIPELINE-20261218.md` (W1 prep merge wait, W2 promotion merge or approval wait).

## Dependents

- `docs/testing/release/README.md` links `rehearsal.md`.
- `tests/skills/test_release_testing_step_files.py` reads `rehearsal.md` and the seed paragraph.

## Pre-check

9 tasks checked by Grep and Glob (no codegraph call needed, no source symbol is changed). All files the plan names exist: `.github/rulesets/protect-staging.json`, `.github/CODEOWNERS`, `docs/testing/release/rehearsal.md`, `docs/testing/release/README.md`, `tests/skills/test_release_testing_step_files.py` (holds `rehearsal_problems` and `seed_paragraph`), `scripts/release_prep.py`, `release.sh`, `promote.sh`. The resume-table rows named in Tasks 5 and 6 ("Open prep", "Open parent without valid GO") exist in the pipeline SKILL.md at lines 39 and 37. Dependents not named by a task: none found.
