# HC2 Contract Ledger (status PASS)

Contract under change: `contract_token` = "before a remediation push the pull request state is exactly OPEN and the head branch exists on origin; otherwise halt `pr_not_open`, push nothing".

Discovery: Grep for the literal push command (`push origin`) across `src/superclaude/skills/sc-pr-submit-protocol` found exactly two command sites (`SKILL.md:338`, `refs/conflict-mechanical.md:197`); Grep for `pr_not_open`, `pr_head_ok`, `HALT_REASONS` and `push_initiated` over `src/superclaude/pr_submit` and the skill (this run, plus `wave1_5-branch-C.md` and `wave1_6-branch-A.md`) found the rest. Semantic retrieval (Augment search, branch `integration`) returned the same set.

| contract_token | role | component_path | discovery_method | classification | unreachability_proof |
|---|---|---|---|---|---|
| open and branch-exists precondition | consumer (push command, Wave 6 fix push) | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338` | exact grep `push origin`, Read | classified: needs the new check | n/a |
| same | consumer (CI repair push) | `SKILL.md:342` ("runs the Wave 6 pre-push head guard") | exact grep, Read | classified: inherits the Wave 6 check | n/a |
| same | consumer (crash re-drive, Branch B) | `SKILL.md:327`, `src/superclaude/pr_submit/recovery.py:163-173` | exact grep, Read | classified: inherits it; `recovery.py` holds no push | n/a |
| same | consumer (`--worktree` runs) | `SKILL.md:262-265` | exact grep, Read | classified: reads move to `$WT` | n/a |
| same | consumer (Tier 1 sync / Tier 2 merge push) | `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:156-197` | exact grep `push origin`, Read | classified: needs its own step 10(d) | n/a |
| open-state read (existing) | evaluator (duplicate) | `src/superclaude/pr_submit/merge_guard.py:515-516,578-579`; `refs/merge-guard.md:153-159` | exact grep `pr_not_open` | classified: draft mode only, kept as a harmless duplicate | n/a |
| open-state read (existing) | producer | `scripts/set-draft-state.sh:108,156` | exact grep `--json state` | classified: draft flow only; the new check does not call it | n/a |
| head binding | evaluator (kept) | `src/superclaude/pr_submit/fsm.py:638-689` | symbol search `pr_head_ok` | classified: unchanged; no state input | n/a |
| new decision | transformer/evaluator | `src/superclaude/pr_submit/fsm.py` (new `pr_open_ok`, after line 689) | proposed | classified: pure, no `gh` or `git` word | n/a |
| stop reason set | consumer | `src/superclaude/pr_submit/conflicts.py:151-178` (`HALT_REASONS`) | exact grep | classified: add `pr_not_open` | n/a |
| halt table and docs | consumer | `SKILL.md:386-406` (Error Handling), `refs/state-machine.md:214-220`, `refs/merge-guard.md:329-349`, `docs/developer-guide/pr-submit-merge-guard.md:21-27` | exact grep | classified: add one row or sentence each | n/a |
| scenario driver (test model) | consumer | `tests/pr_submit/test_merge_guard_scenarios.py:290-298` | exact grep | classified: gets a new mode-independent step; `pre_push` stays unchanged | n/a |
| pins and classification keys | consumer | `tests/pr_submit/test_merge_guard_protocol.py:682-687,849-857`; `tests/skills/test_worker_contract.py:3472-3475,3536-3543`; `tests/pr_submit/test_static_grep.py:136-147,636-715`; `test_conflict_sync_protocol.py:165-170,780` | exact grep | classified: stay unchanged under an additive bullet; two new keys | n/a |
| push idempotency / run log | consumer | `src/superclaude/pr_submit/fsm.py:362-377`, `run_log.py:115` | symbol search | classified: no push record is written on a stop; the halt event gains `pr_state` and `remote_branch` | n/a |

Sibling and duplicate-evaluator sweep (FR-6): the generic head guard (`SKILL.md:338`), the sync head guard (`conflict-mechanical.md:156-164`), the draft-mode guard (`merge_guard.py`) and the crash re-drive (`recovery.py`) were each inventoried above. Ledger rows: 14. Unclassified live consumers: 0. Zero-row ledger: no.

**Status: PASS.**
