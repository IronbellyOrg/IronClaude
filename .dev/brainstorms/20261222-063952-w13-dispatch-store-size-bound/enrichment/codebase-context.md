# Codebase enrichment: dispatch store size bound (issue 821)

Source: direct Read of `record.py`, `cycle.py`, `dispatch.py`, `discover.py`, `github.py`, `predicates.py` at origin/integration d865ad2fc, plus one `mcp__litellm__augment_code-augment_code_search` pass (branch integration) that returned the same `record.py`, `cycle.py:2150-2166`, `docs/designs/issue-watcher.md:513-521` and `tests/issue_watch/test_record.py:2656` sections. Prior static analysis: `.dev/issues/821/analysis/analyze-record.py.md`. No test was run and no live store was read.

## Findings used by the seed brief

- Only `StoreDoc.entries` is unbounded; `considered`, `seen_status`, `rearmed` are pruned to discovered issues and `consumed_log` to 24 h.
- The single commit point is `cycle.py:_commit_store` (lines 2150-2166); it already prunes `consumed_log` before `store.save`. A trim fits there, inside the locked commit and out of dry-run (`_commit_shadow`).
- `record.reset_entry` and `record.rearm` are the two existing deletion functions. Both move `consumed_at` to `consumed_log` first so `day_cap_count` is unchanged. Existing test: `tests/issue_watch/test_record.py:2656` (`test_rearm_removes_the_claimed_entry_and_keeps_the_day_cap_count`).
- Discovery lists only open, trigger-labelled, assigned issues (`github.py:291-309`), so a closed issue's entry is not read until reopened.
- The claim-marker window needs a marker strictly later than `approved_at` (`predicates.py:590-607`); a re-approval after reopen makes an old marker too early.
- Coordinator reads every `claimed` entry (`discover.py:201-228, 396-403`).

## Quality tier

`primary` (Augment search ran cleanly; direct source reads confirmed it).
