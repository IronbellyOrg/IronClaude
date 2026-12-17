# Merge log

Base: variant-1-original.md. Plan: refactor-plan.md (auto-approved). Outputs: merged-verdict.md, merged-verdict.yaml, this file.

## What was applied

- All 20 planned rows (M-01 to M-20) written in plan order with the plan's grades unchanged: 6 Blocking, 11 Medium (M-07 to M-17), 3 Note (M-18 to M-20).
- Evidence for each row copied from the base card (D1 to D13), the variant 2 card (QA-01 to QA-06) or the invariant probe (INV-001 to INV-012); fixes copied from the plan's "Fix to carry" column.
- Provenance comments added per row (Base original, Variant 2 merged per Change #N, invariant probe INV-NNN). Change numbers follow the plan row numbers.
- "Changes not made" section copied from the plan, plus INV-010 (ADDRESSED in the probe, no finding).
- YAML: `unaddressed_invariants` holds INV-001 (sufficiency_challenge, HIGH) and INV-002 (state_variables, HIGH), the two HIGH items in the probe.

## File:line checks in scripts/worktree_cleanup.py (read directly)

| Citation | Result |
|---|---|
| :2304-2305 | Confirmed: `if not untracked and not ignored: return ArchiveResult(True, verified="nothing to save")`. |
| :2348-2361 | Confirmed: early return of `existing[-1]` when nothing is left to do; no patch or bundle is counted. |
| :2495 | Confirmed: `if _has_dev_files(facts.state):` guards step 1 save. |
| :2876-2877 | Confirmed: `SAVE_NEEDED` is set only `if _has_dev_files(facts.state)`. |
| :582-586 | Confirmed: stdout and stderr decoded with `"utf-8", "replace"`. |
| :562 | Confirmed: only `env.pop("GIT_EXTERNAL_DIFF", None)`. |
| :1812-1816 | Confirmed: `after_unknown` is true for rule 3 when `i.after is None` and so on. |
| :2415-2417 | Confirmed: `pr.merged_at` and `pr.number` are read in the commit message. |
| :64, :1201, :1971, :2148, :2642 | Confirmed by symbol search: `ARCHIVE_PART_BYTES`, `processes_inside`, `first_secret`, `_folder_digests`, `git branch -d`. |

Nine ranges checked (the minimum was five); no mismatch with the cards or the probe. The remaining citations (for example :408-413, :2568-2583, :1511-1514, :3149-3156) were copied and not re-read.

## Contradictions and oddities (not edited, reported only)

1. `finding_counts.label_high: 6` was given in the task. The plan and the probe do not yield 6: the probe has 2 HIGH, and the plan has 6 Blocking. Copied as instructed.
2. `source_cards` paths (`reviewer-cards/reviewer-1-card.md`, `reviewer-2-card.md`) do not exist in the folder; the cards are `variant-1-original.md` and `variant-2-original.md`. Copied as instructed.
3. M-20 groups INV-012, which the probe grades MEDIUM (decision), under a Note. Plan grade kept.
4. M-03 is graded Blocking (safety) while "Changes not made" says QA-03 is not a safety leak; no conflict (the Blocking grade rests on D3 and D4), but the QA-03 part of the fix is functional only.
5. The plan's M-01 fix cites :2348-2361 and the probe confirms it; D1 on its own did not cite it. No conflict.
6. M-16 text says "D5 withdrawn as no anchor" yet D5's card grade is Medium; consistent with the plan row.
