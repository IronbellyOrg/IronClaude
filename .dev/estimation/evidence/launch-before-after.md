# Launch level and chain row before and after the switch, snapshot 941292874988

This file shows, for every completed claim of a public repository with a linked merged pull request in snapshot `941292874988`, the launch level and chain row the claim gave before the switch (its recorded complexity word and recorded hours, as in `registry-per-claim.md`) beside what the adopted estimator gives now. Every number is computed by `.dev/estimation/tools/launch_before_after.py` from `.dev/estimation/dataset/941292874988/dataset.jsonl` and `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` (sha256 3ab2b665f91cb5f5a24f24e48e6f2c05f4abc991ae9f8e280693482ecb3bb321, adopted arm `class-median`; its header `dataset_sha256` equals the sha256 of this snapshot's `dataset.jsonl`). The new word and hours come from the lookup script itself (`scripts/estimate_lookup.py`, loaded by path: `check_table`, `owner_values`, `evaluate_class` and `_headline` with phase 3); the constants are those of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`.

Dated record: the rows were computed with the table whose sha256 is named above and with the class p50 printed unrounded. The shipped table has been rebuilt since (first a new `source_commit`, then, in issue 1183, the owner policy values in its header; its figures did not change), and the lookup now prints a class p50 with at most two decimals, rounded half up. No level or chain row here changes: the levels compare hours with 16 and every class p50 here is under 7 hours. This file is not rerun.

## How the new word and the new hours are made

- New word: `_headline` gives `complex` when the structural word of the record's `subsystems` is `complex`. When it is `not-complex`, it gives `simple` when the recorded hours (`claim_estimate_hours`) are at most `band_simple_medium_h` (4) and `medium` above it. The class p50 never decides the word, and the new word is never the "simple or medium" row of `chain_row`. With no structural word or no recorded hours there is no new word: the recorded word is kept and the row says so.
- Approximation: `_headline` compares the breakdown `Total:` of the estimate worker with the band. Past claims have no worker breakdown, so the recorded hours stand in for the breakdown `Total:`. This is an approximation, because the worker's `Total:` was never stored.
- New hours: the active-hours p50 at 900 s of the exact class (issue type and structural word) when its n is at least 3 (the floor), else the p50 of the pooled class (all types, same word) when its n is at least 3, else the recorded hours, marked `no class figure; recorded hours used (past claims have no worker breakdown)`. n is the n of the figure at 900 s that `evaluate_class` returns, not `n_records`. The new hours set only the `Effort estimate:` and never the word.
- Type: the GitHub issue type of the record is the type the lookup gets. For a claim with no issue type the lookup reads no exact class (the table's no-type row is never read by it) and goes to the pooled class. A type other than Feature or Bug gives `worktree` and no chain row, before and after.
- Zero predicted paths: a record with zero predicted paths counts as `not-complex`, but the lookup returns before `evaluate_class` for it, so `_headline` keeps the Total, here the recorded hours, as the hours; its word follows the band rule above. The dataset does not mark these records: past claims hold no predicted paths at all, and `subsystems` has no zero-paths mark. The stand-in used here is a linked merged pull request whose paths number zero (`subsystems.paths.acquired` is 0). Records with no linked merged pull request are marked `no-linked-pr` (the table's class `no-paths`) and are not rows here. Counts of both are under Counts.
- Table check: `check_table` runs for each repository as the lookup runs it. A repository the table does not cover is refused (`repository not covered`), and its claims get the recorded hours.
- Launch level and chain row: `per_claim.launch_level(type, new word, new hours)` and `per_claim.chain_row(type, new word)`. A row is marked when its launch level (full or worktree) or its chain row changed.

## Row count

Rows in this file: 50. The `per_claim.py` generator lists every public record for which `per_claim.claim_row` returns a row; `claim_row` over the same public records of this snapshot gives 50 rows. The two counts are equal. `per_claim.generate` was not run here, because it would overwrite `registry-per-claim.md`. The committed `registry-per-claim.md` is for snapshot `4ee616f7a807` and lists n 50 claims; the public `dataset.jsonl` of that snapshot has the same sha256 as this snapshot's.

## Rows of public repositories

| Claim | Type | Old word | Old hours | Old level | Old chain row | New word | New hours | New level | New chain row | Changed | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ironbellyorg/ironclaude#289 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#290 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#315 | Bug | complex | 24 | full (bug) | Bug, complex | complex | 5.079722 | full (bug) | Bug, complex | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#326 | Feature | complex | 40 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#331 | Feature | complex | 48 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#346 | none | complex | 24 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#352 | none | medium | 12 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 12 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#361 | none | complex | 24 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#375 | Feature | medium | 12 | full (simple or medium feature of 16 hours or less) | Feature, medium | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#384 | none | complex | 40 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#389 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#390 | none | complex | 10 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#393 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#394 | none | complex | 48 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#438 | none | complex | 18 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#440 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#441 | none | complex | 40 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#443 | none | medium | 6 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 6 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#450 | none | complex | 20 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 20 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#454 | none | complex | 38 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#472 | none | simple | 2 | worktree (could not read type, complexity or hours) | no row (type none) | simple | 2 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours at most the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#473 | none | simple | 2 | worktree (could not read type, complexity or hours) | no row (type none) | simple | 2 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours at most the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#504 | Feature | complex | 18 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#512 | Feature | complex | 12 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#517 | Bug | medium | 8 | full (bug) | Bug, medium | complex | 5.079722 | full (bug) | Bug, complex | CHAIN | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#597 | Bug | simple | 3 | full (bug) | Bug, simple | simple | 3 | full (bug) | Bug, simple | same | not-complex, recorded hours at most the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#599 | Feature | medium | 8 | full (simple or medium feature of 16 hours or less) | Feature, medium | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#606 | Feature | complex | 56 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#610 | Task | simple | 2 | worktree (could not read type, complexity or hours) | no row (type Task) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type Task) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#624 | Feature | complex | 30 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#638 | Feature | complex | 14 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#651 | Feature | medium | 8 | full (simple or medium feature of 16 hours or less) | Feature, medium | medium | 8 | full (simple or medium feature of 16 hours or less) | Feature, medium | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#668 | Feature | complex | 18 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#669 | Feature | medium | 12 | full (simple or medium feature of 16 hours or less) | Feature, medium | medium | 12 | full (simple or medium feature of 16 hours or less) | Feature, medium | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#676 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#687 | Feature | complex | 30 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#698 | Bug | complex | 20 | full (bug) | Bug, complex | complex | 5.079722 | full (bug) | Bug, complex | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#703 | Task | medium | 6 | worktree (could not read type, complexity or hours) | no row (type Task) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type Task) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#737 | Bug | medium | 6 | full (bug) | Bug, medium | complex | 5.079722 | full (bug) | Bug, complex | CHAIN | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#751 | Bug | medium | 8 | full (bug) | Bug, medium | medium | 8 | full (bug) | Bug, medium | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#758 | Feature | simple | 3 | full (simple or medium feature of 16 hours or less) | Feature, simple | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#764 | Bug | complex | 18 | full (bug) | Bug, complex | complex | 5.079722 | full (bug) | Bug, complex | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#780 | Bug | medium | 8 | full (bug) | Bug, medium | medium | 8 | full (bug) | Bug, medium | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
| ironbellyorg/ironclaude#826 | Feature | complex | 12 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#834 | Feature | medium | 12 | full (simple or medium feature of 16 hours or less) | Feature, medium | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#838 | none | complex | 32 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#848 | Feature | medium | 6 | full (simple or medium feature of 16 hours or less) | Feature, medium | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
| ironbellyorg/ironclaude#879 | none | complex | 12 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#922 | Task | simple | 3 | worktree (could not read type, complexity or hours) | no row (type Task) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type Task) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
| ironbellyorg/ironclaude#926 | Feature | simple | 3 | full (simple or medium feature of 16 hours or less) | Feature, simple | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |

## Counts

Public rows: 50. Changed launch level: 6. Changed chain row: 8. Both changed: 6. Unchanged: 42.

New hours from a class p50: 38 (exact class 16, pooled class 22). Recorded hours used: 12. No recorded hours: 0. Recorded word kept for lack of a new word: 0.

Zero predicted paths (stand-in: zero paths in the linked pull requests): 0 public rows. Public records with no linked merged pull request (not rows): 5.

The class each key of the public rows resolves to:

| Type | Structural word | Class used | n at 900 s (exact class when thin) | p50 (hours) | Rows |
| --- | --- | --- | --- | --- | --- |
| Bug | complex | pooled | 5 | 5.079722 | 5 |
| Bug | not-complex | none (exact and pooled thin) | 1 | none | 3 |
| Feature | complex | exact | 3 | 6.736667 | 16 |
| Feature | not-complex | none (exact and pooled thin) | 0 | none | 2 |
| Task | complex | pooled | 5 | 5.079722 | 3 |
| none | complex | pooled | 5 | 5.079722 | 14 |
| none | not-complex | none (exact and pooled thin) | 0 | none | 7 |

## Non-public repositories (counts only)

Records: 7. Rows (a linked merged pull request): 7. Changed launch level: 0. Changed chain row: 0. Rows whose table check was refused, by cause: `repository not covered`: 7. Rows that rest on the recorded hours: 7. Zero paths: 0. Records with no linked merged pull request: 0. No repository is named.

## What rests on thin data

- Class `Bug, not-complex`: exact n 1, pooled n 1, both below 3. Its 3 rows rest on the recorded hours only (no class figure): ironbellyorg/ironclaude#597, ironbellyorg/ironclaude#751, ironbellyorg/ironclaude#780.
- Class `Feature, not-complex`: exact n 0, pooled n 1, both below 3. Its 2 rows rest on the recorded hours only (no class figure): ironbellyorg/ironclaude#651, ironbellyorg/ironclaude#669.
- Class `none, not-complex`: exact n 0 (no issue type: the lookup reads no exact class), pooled n 1, both below 3. Its 7 rows rest on the recorded hours only (no class figure): ironbellyorg/ironclaude#352, ironbellyorg/ironclaude#393, ironbellyorg/ironclaude#440, ironbellyorg/ironclaude#443, ironbellyorg/ironclaude#450, ironbellyorg/ironclaude#472, ironbellyorg/ironclaude#473.

Rows of non-public repositories that rest on the recorded hours only: 7 of 7 (counts only).

## Input for the coordinator's report

What `result.md` needs. Each part is generated from the file it names.

### New coverage counts

Copied unedited from `.dev/estimation/evidence/dataset-rebuild-20261203.md` (section "What the numbers say"):

> - Public records: 55 included; `complete` 7, `partial` 16, `unavailable` 32. These are the same three counts as the old snapshot `4ee616f7a807` (7, 16, 32).
> - Non-public records (bare counts, no repository named): 7 included; `complete` 0, `partial` 1, `unavailable` 6.
> - All records: 62 included (55 public and 7 non-public, as in the old manifest); `complete` 7, `partial` 17, `unavailable` 38.

### Final constants

Read from the `estimate_constants` block of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`:

| Key | Value |
| --- | --- |
| phase | `3` |
| floor | `3` |
| registry_path | `".dev/estimation/subsystems.json"` |
| table_path | `"data/estimate-table.json"` |
| primary_idle_s | `900` |
| clock_end | `"merge"` |
| band_simple_medium_h | `4` |
| range_quantiles | `["p25", "p75"]` |
| allowance_form | `"total_share"` |
| allowance | `0` |

### Classes that now have a figure

Rows of the structural family of `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` whose active-hours figure at 900 s has n of at least the floor 3:

| Type | Word | n | p50 (hours) |
| --- | --- | --- | --- |
| Feature | complex | 3 | 6.736667 |
| all types (pooled) | complex | 5 | 5.079722 |

### What the code refused

Copied unedited from `.dev/estimation/evidence/dataset-rebuild-20261203.md`: the rebuild command, its refusal, the decision to build afresh and the fresh build that was used instead:

> `uv run superclaude estimate rebuild 4af79006e845 --rescan-transcripts` (run from the repository root, 3 Dec 2026, about 20:49 UTC).

> superclaude.cli.estimate.rebuild.RebuildError: the inputs read for the rebuild differ from the hashes of the first snapshot

> The owner's coordinator decided on 3 Dec 2026 that a fresh build over the same raw pages is allowed. The refusal record above is kept as it was written (its "No coverage counts exist" line was true when written and is replaced by the counts below). The first snapshot, its manifests and `survey-local.json` were not edited.

> Command: `uv run python -I ./artifacts/fresh-build.py` of the plan package (`.dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py`), run from the repository root, 3 Dec 2026 about 21:00 UTC. It exited 0 and printed `new snapshot 941292874988; included 62, excluded 229`. It printed no refusal and no skipped-input message.

In this run `check_table` refused the table for rows of non-public repositories: `repository not covered` for 7 rows (counts only). It refused no public row.
