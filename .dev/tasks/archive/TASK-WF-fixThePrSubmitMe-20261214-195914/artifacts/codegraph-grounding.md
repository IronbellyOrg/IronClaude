# Codegraph grounding: TASK-WF-fixThePrSubmitMe-20261214-195914

## Run state

- index_state: fresh (`codegraph_status`: 0 added, 0 modified, 0 removed; latest file indexed 2026-12-14T19:58:35Z)
- checked_at: 2026-12-14T19:59Z
- worktree_root: the issue-1047-guard worktree of IronClaude
- projectPath: the same worktree root
- access mode: MCP tools listed and used (`codegraph_status`, `codegraph_callers`)
- note: the status line says 271253 references from an interrupted index run are pending, so caller and impact edges can be missing. Every caller row below was cross-checked with Grep (the floor); an empty answer is never read as "no callers".

## Resolved symbols

| Symbol or file | Where | Note |
|---|---|---|
| `FinalEvidence.security_review` | src/superclaude/pr_submit/merge_guard.py:565 | string field; allowed values at `_SECURITY_REVIEW_VALUES` line 65 |
| `final_release_decision` | src/superclaude/pr_submit/merge_guard.py:588 | already releases on `answered` and `absent` (row 16, line 663) and holds `pending` / `unobservable` (line 647) |
| `codex_review_state` | src/superclaude/pr_submit/reviewers.py:141 | existing pure Codex marker reader; the pattern the new classifier follows |
| `_augment_entries`, `_sha`, `_json_object`, `_login_of` | src/superclaude/pr_submit/classifier.py:56, 138, 166, 35 | helpers the classifier reuses (author filter, 40-hex sha, duplicate-key-rejecting JSON) |
| `reviewer_identities` | src/superclaude/pr_submit/reviewers.py:47 | Codex bot login and app slug from the detection contract |
| evidence table row for `security_review` | src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:204 | the row that says `unobservable` until defined |
| probe table row and observation bullet | refs/merge-guard.md:395 and :409-415 | repeat "unobservable" and "defining it is a code change" |

## Dependents

- `final_release_decision`: tests/pr_submit/test_merge_guard.py:1164 (`final` helper), :1105; tests/pr_submit/test_merge_guard_scenarios.py:585 (`_ready_call`), :624 (`final_release`); re-export in src/superclaude/pr_submit/__init__.py. No production Python caller: the skill calls it as documented in refs/merge-guard.md section 5, step 3.
- `FinalEvidence`: constructed in tests/pr_submit/test_merge_guard.py (:1115, :1161, :1177, :1329, :1332) and test_merge_guard_scenarios.py:583 (the `evidence` helper, which hardcodes `unobservable` when Codex is configured, line 567).
- Pins on the old wording: tests/pr_submit/test_merge_guard_protocol.py:234-238 (four values and `security_review_unknown`), :1208-1211 (row cell starts with "`security_review`: `unobservable` until the evidence value is defined in code"), :1245-1261 (every FinalEvidence field named in the evidence table).
- `codex_review_state` callers (pattern reference): reviewers.py:217 (`_codex_selection`), tests/pr_submit/test_codex_reviews.py:216; export at __init__.py:117 and :222.
- Plugin mirror: `git ls-files plugins` lists no merge-guard or reviewers file, so there is no tracked plugin copy to update. The `.claude/` copy is made by `make sync-dev` and is never staged.

## Pre-check

Run at Wave 4 with Grep and Read (read-only; the plan was not edited):

- Task 1: `reviewers.py` imports `_augment_entries`, `_json_object` and `_sha` already (lines 25, 28, 31); `__init__.py` has the `from .reviewers import (...)` block and `__all__` (line 135). Real.
- Task 2: `tests/pr_submit/test_codex_reviews.py` defines `CONTRACT` and `CODEX`; the new test file does not exist yet. Real.
- Task 3: `created` (line 1569), `evidence` (line 529), `final_release` (line 624) and the run's `ready_calls` exist in `tests/pr_submit/test_merge_guard_scenarios.py`; `HEAD` comes from `tests/pr_submit/test_set_draft_state.py`, `TARGET` is line 42. Real.
- Task 4: `make sync-dev` (Makefile:110), `make verify-sync` (:176) and `make lint` (:48) exist; the pinned tests are at test_merge_guard_protocol.py:234 and :1208-1211. Real.
- Dependents no task names: none found. `tests/pr_submit/test_merge_guard.py` keeps its `clean_evidence` helper and is intentionally unchanged.
- Caveat: the index reported pending references, so the dependents list rests on Grep as well as codegraph.
