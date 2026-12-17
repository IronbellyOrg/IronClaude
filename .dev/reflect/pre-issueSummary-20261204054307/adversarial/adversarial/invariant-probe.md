# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: `reflect-reviewer` agent, opus alias, read-only. Claim under test (consensus-summary.md): "Correcting the seven listed Blocking points and stating the C-008 reading is enough to make the plan safe to execute." Orchestrator verified INV-002 (sweep/commands.py `_find_root` stops at the first `.git`, file or folder) and INV-004 (`ReadFailed` is a plain `Exception` at probes.py:150, raised by `_stable` at probes.py:706, and `parse_time` returns None for a non-string at probes.py:484-491) by Reading those lines.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | A `--check` that exits 0 proves the sweep will accept the copy. It does not: `--check` tests only that files exist, the copy matches its hash and the original is unchanged. It cannot test the Orca-side run id and dispatch id match, that `source_path` is named in the brief, the status match, the folder-and-symlink checks or the window. The coordinator then removes the worktree on exit 0, and the row can still end "could not determine". | UNADDRESSED | HIGH | plan:59, :90, :104, :145 |
| INV-002 | state_variables | `keep` writes into the folder the sweep reads. With no `--root`, `_check_root` walks up from the current folder to the first `.git`; a child worktree has a `.git` file, so a coordinator whose shell is inside a child writes the copy into that child, `--check` passes there, and `orca worktree rm` deletes the copy with the worktree. | UNADDRESSED | HIGH | sweep/commands.py:73-93; plan:44, :145 |
| INV-003 | state_variables | Writes happen in a safe order. A crash after the copy is replaced but before the receipt is written leaves a copy with no receipt; a rerun with the same bytes "succeeds and changes nothing", so the receipt is never written and `--check` fails for good. | UNADDRESSED | MEDIUM | plan:46, :59, :145 |
| INV-004 | guard_conditions | The new reader cannot crash the sweep. `_read_contracts` catches `OSError`, `ValueError` and `OverflowError` only; `ReadFailed` is a plain `Exception` raised by `_stable`; and `parse_time` returns None for a non-string `kept_at`, so a window comparison raises `TypeError`. The plan's "none of them raises" lists only the named refusals. | UNADDRESSED | HIGH | probes.py:150, :490-491, :706, :2053; plan:90, :96, :104 |
| INV-005 | collection_boundaries | One brief names one contract path. `_read_contracts` writes one `contract <dispatch>` row per candidate; an extra candidate that is "outside root" or "contract not readable" stays `unscanned`, and `_source_flags` forces could-not-determine even after a copy is accepted. The C-007 fix removes only the "worktree gone" row. | UNADDRESSED | MEDIUM | probes.py:2026-2052; classify.py:930-934, :1071-1072; plan:88 |
| INV-006 | interaction_effects | The receipt's `source_path` is spelled exactly like one of the brief's candidate paths. Relative candidates are `normpath`-ed; the writer may resolve `--from` or a parent may be a symlink; the copy is then refused as "source path not named in the brief". | UNADDRESSED | MEDIUM | models.py:51-54, :90; probes.py:1266; plan:46, :90 |
| INV-007 | sufficiency_challenge | Orca still reports a settled outcome after the worktree is removed; no fixture records a worker-show taken after removal, and Task 10 has no stop-blocked branch if the row is not finished. | UNADDRESSED | MEDIUM | classify.py:118-119, :255-268, :366-371; plan:160-164 |
| INV-008 | guard_conditions | `--check` validates `--dispatch` against `DISPATCH_ID_RE`; only write mode is said to. A value such as `..` would make `--check` read outside `.dev/run-contracts/` (read only). | UNADDRESSED | LOW | plan:46, :59 |
| INV-009 | interaction_effects | Fixing C-009 is enough. Task 7's acceptance text at plan:124 still lets a row finish through the guard-refused branch; that line must change with the fix. | UNADDRESSED | LOW | plan:124; classify.py:361-365 |
| INV-010 | state_variables | The copy outlives the Coordinator checkout that holds it; Task 9 states the root rule but nothing says what happens when that checkout is retired. | ADDRESSED | LOW | plan:145, :71 |

Category notes from the fault-finder: count_divergence has no finding (size limit agrees on both sides, window bounds are inclusive on both ends, receipt keys agree between writer and reader).

## Summary

- **Total findings**: 10
- **ADDRESSED**: 1
- **UNADDRESSED**: 9
  - HIGH: 3 (INV-001, INV-002, INV-004)
  - MEDIUM: 4 (INV-003, INV-005, INV-006, INV-007)
  - LOW: 2 (INV-008, INV-009)

## Gate

CONVERGENCE BLOCKED: 3 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001, INV-002, INV-004
These invariant violations must be resolved before convergence can be declared.
MEDIUM warnings: INV-003, INV-005, INV-006, INV-007 (do not block).
Depth is `standard`, so no Round 3 exists to resolve them; the items are carried into the return contract as `unaddressed_invariants` and into the merged findings (graded by the review severity rule, where the probe's HIGH label is information and not the grade).
