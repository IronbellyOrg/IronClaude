# Codegraph grounding for TASK-WF-designSpecRegen1-20261222-053854

This package is the first regeneration of TASK-WF-designSpec-20261222-044656 (route regenerate, Wave 4R). The readiness check and the symbol lookups of that run apply unchanged: same checkout, no edit to the source tree between the two runs (only the design text and plan evidence changed).

## Run state

- index_state: fresh
- checked_at: 2026-12-22T04:46:56Z (the one `codegraph_status` call of this run; "Changes since index: 0 added, 0 modified, 0 removed", 5620 files); not repeated for the regeneration
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1041
- projectPath passed on every call: the same path
- access: mcp (`codegraph_status`, `_search`, `_node`, `_callers`, `_callees`, `_impact` listed)
- tokens: none (no degraded graph state)

## Resolved symbols

Each row was located by codegraph and the range was read before the plan names it.

| Symbol | Location | How resolved |
|---|---|---|
| `LENSES` | `src/superclaude/cli/review/findings_v2.py:39` | Read; only use is `findings_v2.py:108` |
| `check_finding` | `src/superclaude/cli/review/findings_v2.py:58` | `codegraph_impact` (52 symbols) and Read of lines 58-130 |
| `check_anchor_or_citations` | `src/superclaude/cli/review/findings.py:149` | Read lines 149-161 |
| `check_citation_shape` | `src/superclaude/cli/review/findings.py:123` | Read |
| `check_citation_file` | `src/superclaude/cli/review/findings.py:164` | Read lines 164-198 |
| `check_finding_citations` | `src/superclaude/cli/review/findings.py:201` | Read lines 201-214; the member loop at 208-214 appends one row per well-formed citation with no cap (the reason a default call with nine valid citations returns nine rows) |
| `_check_finding` | `src/superclaude/cli/review/findings.py:217` | Read lines 217-248 |
| `PRIMARY_ROLES`, `annotate` | `src/superclaude/cli/review/cluster.py:67`, `:126` | Read lines 60-150 |
| `command` (verify-citations) | `src/superclaude/cli/review/verify_cmd.py:76`, call at `:103` | Read lines 60-144 |
| `STATES`, `FROZEN_FIELDS`, `new_manifest`, `validate`, `sha256_json` | `src/superclaude/cli/review/manifest.py:39`, `:55`, `:111`, `:192`, `:87` | `codegraph_node` symbol outline |

## Dependents

Call edges only; an empty or short list never shows absence.

- `check_finding_citations`: `command` at `src/superclaude/cli/review/verify_cmd.py:76` (call line 103), and `test_the_shared_check_flags_a_findings_v1_core_finding_with_a_bad_citation` at `tests/review/test_review_verify_citations.py:98` (call lines 132 and 144, confirmed by reading).
- `check_citation_file`: only `check_finding_citations` (`findings.py:212`).
- `check_anchor_or_citations`: `check_finding` (`findings_v2.py:58`), `_check_finding` (`findings.py:217`, call at line 231), `test_grading_anchor` (`tests/review/test_review_findings_v2.py:208`).
- `check_finding` impact (depth 2, 52 symbols): `parse_block` (`findings_v2.py:179`), `_convert` and `convert_card` (`src/superclaude/cli/review/card_convert.py`), `command` in `src/superclaude/cli/review/cluster_cmd.py:133`, `command` in `verify_cmd.py:76`, and tests in `tests/review/test_review_findings_v2.py`, `test_review_card_convert.py`, `test_review_cross_caller.py`, `tests/review/test_review_findings.py`, `tests/cli/reflect/test_shadow_skill_contract.py`.
- `annotate` (cluster): `test_primary_citation_rule` (`tests/review/test_review_cluster.py:274`), `test_fingerprint_of_a_citation_only_finding_uses_an_empty_section` (`:233`), `_members` (`cluster.py:251`), `scripts/reflect_cluster_pairs.py:113`, `scripts/reflect_stage0a_replay.py:300`.
- `manifest.py` is used by `scripts/reflect_shadow_exit.py`, `src/superclaude/cli/review/manifest_cmd.py`, `tests/cli/reflect/test_panel_engine.py`, `test_shadow_exit_script.py`, `test_panel_contract_lint.py` and `tests/review/test_review_manifest.py`. This plan does not edit it.

## Pre-check

Run before the reflect call, read-only, no new readiness check (index_state stays fresh from the Run state above).

- Files named by tasks exist: `findings.py`, `findings_v2.py`, `cluster.py`, `verify_cmd.py`, `manifest.py`, and the tests `test_review_findings_v2.py`, `test_review_cluster.py`, `test_review_verify_citations.py`, `test_review_manifest.py`, `test_review_card_convert.py`, `test_review_cross_caller.py`, `test_review_findings.py`, `tests/cli/reflect/test_shadow_skill_contract.py`; also `.dev/iterations/iteration-4/stories/1041.md` (named by Task 10).
- Symbols and test names resolve: `LENSES` (`findings_v2.py:39`), `check_finding_citations`, `check_anchor_or_citations`, `check_citation_file`, `_check_finding`, `parse_block(text, *, lens=...)` (`findings_v2.py:179`), `annotate` and `PRIMARY_ROLES`, `test_lens_argument_must_be_a_lens` (`:408`), `test_table_row` (`:403`), `test_grading_anchor` (`:208`), `test_primary_citation_rule` (`test_review_cluster.py:274`), `test_fingerprint_of_a_citation_only_finding_uses_an_empty_section` (`:233`), `test_core_finding_rejects_a_bad_citation_or_no_anchor_and_no_citation` (`test_review_findings.py:249`).
- Test helpers named by Task 4 exist in `tests/review/test_review_findings_v2.py`: `err`, `base`, `v2report`, and `line` (imported from `test_review_findings`).
- The 13 manifest directory names of Task 2 were selected by the exit-script rule in the first run: 13 of 31 tracked manifests are shadow and published; `shadow02` is clustered and `shadow01` has no manifest.
- Dependents of the touched symbols that no task names: `scripts/reflect_cluster_pairs.py:113` and `scripts/reflect_stage0a_replay.py:300` call `annotate`, which this plan does not change; `src/superclaude/cli/review/cluster_cmd.py:133` and `card_convert.py` reach `check_finding`, and Task 3 names the tests that cover them. No unnamed dependent is edited by this plan.
- Not run: any test, lint or sync command; this pre-check reads code only.
