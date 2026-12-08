# Codegraph grounding (regenerated plan; copied from the first plan, facts re-read by the review)

## Run state

- index_state: fresh (MCP `codegraph_status`: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-03T17:44:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
- access: mcp
- tokens: graph:stale (note: the status answer also listed ~140 files as "indexing in progress" after the branch switch to clayphi/issue-721-wrapup, and 4 unresolved references from an interrupted run, so every graph row is a lead only)
- Source of every fact below: Read and Grep of the live files; no graph row was cited.

## Resolved symbols

- `src/superclaude/cli/estimate/rebuild.py`: `rebuild(first_id, root, registry_path, summary_dir)` reads `local/<first_id>/transcript-intervals.jsonl` (the scan of 30 Nov 2026) and refuses when `transcript_interval_sha256` differs from the first snapshot.
- `src/superclaude/cli/estimate/transcripts.py`: `PROJECTS`, `transcript_files`, `scan(projects, repos)`, `run(root, projects, survey_path)` (writes `transcript-intervals.jsonl` and `transcript-coverage.json` into the pending non-public folder; no CLI verb calls it).
- `src/superclaude/cli/estimate/cli.py`: `estimate_group` verbs `survey`, `acquire`, `build-dataset`, `rebuild`, `table`, `build-table`, `collect`.
- `src/superclaude/cli/estimate/active_time.py`: `coverage_of` gives `complete`, `partial` or `unavailable`; the record field is `active_coverage`.
- `src/superclaude/cli/estimate/estimate_table.py`: `build()` writes the header with `primary_idle_s: None`, `clock_end: None`, `adopted_arm: None` (lines 106 to 124); `run(snapshot, source_commit, out, definitions)`.
- `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`: `owner_values` (line 856), `check_allowance` (line 839; `total_share` accepts a number of 0 or more), `_headline` (line 1467; phase 3 uses the class p50 only when `table["header"]["adopted_arm"]` is not null), `_phase`, `_apply`.
- `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: Definitions, Phases, Constants block (`phase` 1, owner values `null`).
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: Step 4b "estimate job (shadow)" (line 64), rubric table (lines 88 to 96), Wave 5 step 3 "Launch level rule" (line 107).
- `.dev/estimation/tools/per_claim.py`: `launch_level`, `chain_row`, `generate` (writes `.dev/estimation/evidence/registry-per-claim.md`).

## Dependents

- Tests that pin the shipped phase-1, all-null state and must change with the switch: `tests/skills/test_issue_estimate_constants.py` (`test_shipped_block_is_in_the_shipped_state`, `shipped_state_problems`, `test_phases_section_states_the_state_and_names_the_status_document`), `tests/estimate/test_estimator_status.py` (`test_owner_values_are_null_in_the_shipped_block`, and the line form of every owner key), `tests/estimate/test_estimate_table.py` (header `adopted_arm` null).
- Tests that read the claim text and may pin "shadow": `tests/skills/test_issue_estimate_claim_wiring.py`, `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_estimate_apply.py`, `tests/skills/test_issue_estimate_agent.py`.
- `make sync-dev` copies `src/superclaude/skills/sc-issue-protocol/` to `.claude/skills/sc-issue-protocol/`; the copy is never staged.

## Pre-check

- 16 of 16 named files exist and 9 of 9 named symbols resolve (checked with test -e and grep on the live files).
- Dependents no task names: none found. `.dev/estimation/preregistration.draft.json` is handled by a conditional line in Task 1.
- Open point carried into the plan: the label of `adopted_arm` is not named by the design; Task 8 uses `class-median` and tells the pull request to flag it. The old design note (`.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round3-advocate-A.md`, INV 003) ties adoption to a back-test hash; the owner removed the back-test on 3 Dec 2026, so no hash is recorded.

## Revision 1 (regenerate route)

- Every file:line this plan names was re-read by the evidence validator of the review of the first plan (87 of 87 held; report `.dev/reflect/pre-TASK-WF-finishIssue721Th-20261203-174553-20261203174826/REPORT.md`). The graph index was not consulted again.
- Facts added by the review and used in this plan: `rebuild()` needs `survey.json` and `survey-local.json` in the first snapshot `4af79006e845`; the basis line holds the snapshot date and `source_commit[:7]`, never a snapshot id; `evaluate_class` falls back from the exact class to the pooled class; `union_hours` at `idle_seconds` 900 is the working-time field.
