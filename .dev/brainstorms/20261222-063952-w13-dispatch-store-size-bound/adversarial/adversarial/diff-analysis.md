# Diff Analysis: spec Comparison

<!-- Template: ~/.claude/skills/sc-adversarial-protocol/refs/artifact-templates.md Section 1 plus SKILL.md Shared Assumptions (AD-2). Variants are blind: A, B, C. Taxonomy tags [L1] surface, [L2] structural, [L3] state mechanics (AD-5). -->

## Metadata
- Generated: 2026-12-22T06:53:13Z
- Variants compared: 3 (blind labels A, B, C; mapping kept outside the blind folder)
- Total differences found: 30 (4 structural + 9 content + 4 contradictions + 9 unique contributions + 4 promoted shared assumptions)
- Categories: structural (4), content (9), contradictions (4), unique (9), shared assumptions (4 promoted of 9)
- Debate denominator (S + C + X + A): 21 diff points

## Structural Differences
| # | Area | Variant A | Variant B | Variant C | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 [L1] | Section layout | The 10 required sections, then a final `Corrections to the seed brief` section. | Same as A. | The 10 sections; Corrections sits inside section 2 as a subsection. | Low |
| S-002 [L1] | Presentation of eligibility and risk | Eligibility clause table plus a state-by-state bullet list; 5-column risk table with a `Guard` column. | State table plus a numbered clause list; 4-column risk table. | State table only; 4-column risk table; wrong-rule rows, not guards. | Low |
| S-003 [L2] | Acceptance-test layout | One table per test file; 20 named tests (11 record, 7 cycle, 1 discover, 1 audit). | One table with a file column; 16 named tests. | Bullet lists per file; 10 named tests, `test_w13_` prefix; states the mixed-store shrink test has no honest seed. | Medium |
| S-004 [L2] | Requirements list form | 15 requirements, each tagged MUST or SHOULD. | 14 requirements, one tagged MUST NOT. | 10 requirements; REQ-010 is a release-blocking negative requirement. | Low |

## Content Differences
| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity |
|---|-------|--------------------|--------------------|--------------------|----------|
| C-001 [L3] | Which entries may be dropped | Launch-free `failed`, and `abandoned` `attempts_exhausted` (launches 0; `consumed_at`, `pending_at`, `operation_id` null); issue absent from this cycle's complete discovery. | Same set and same proof as A. | Empty set: every state is kept, including `failed` and `attempts_exhausted`. | High |
| C-002 [L3] | Age clause | Entry `updated_at` must be at least 24 hours old, so a flapping discovery resets an attempt count at most once a day. | No age clause. | Rejects any age cutoff. | Medium |
| C-003 [L2] | Function API and seam | `serialize`, `trim_eligible(entry, discovered, now)`, `trim_entries(doc, discovered, now, *, limit)` returning `(doc, removed, size)`; `trim_eligible` is the seam for a later completion proof. | `serialize_store`, `trim_store(doc, discovered, limit)` returning `(doc, TrimReport)`; no clock. | Only `serialize_store`; no deletion function; no empty candidate helper. | Medium |
| C-004 [L2] | Overflow signal and files touched | Two audit warnings, `store_trimmed` and `store_over_bound`; no `status --json` key; touches `audit.py`. | One audit warning, `store_size_limit`, with `store_bytes` and `trimmed_entries`; no status key; touches `audit.py`. | A read-only `store_size` status object; no audit reason, no stored field; touches the status path in `cycle.py`. | Medium |
| C-005 [L2] | Stance on the issue's acceptance criterion | Meets it: a store seeded above 1 MiB with eligible entries is trimmed and every protected entry survives. States the trim often frees little on real stores. | Same as A; states a store full of `claimed` entries is not bounded by this change. | Does not meet it; says the mixed-store shrink criterion cannot honestly pass and records it as a release blocker. | High |
| C-006 [L3] | Treatment of `failed` entries | Drop when launch-free, undiscovered and 24 h old; loses only the attempt count and backoff. | Drop when launch-free and undiscovered; the attempt counter restarts. | Keep: elapsed backoff does not clear attempts, and dropping would reset retry policy. | Medium |
| C-007 [L3] | Treatment of the `attempts_exhausted` tombstone | Drop; marked an owner-visible change to flag in the PR (the issue may launch once on its standing approval instead of waiting for `reset`). | Drop; says it is the one entry whose loss relaxes a launch block, accepted as low risk. | Keep: it still blocks a fresh launch. | High |
| C-008 [L2] | Effort estimate | 10.25 hours. | 14.0 hours. | 9 hours, for observation only. | Medium |
| C-009 [L1] | Documentation updates | Adds design row T-16 and marks FU-11 done. | Updates FU-11 and the section 7.5 table. | No design-document change. | Low |

## Contradictions
Each row cites text from the blind copies `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`.

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 [L3] | Does dropping an `attempts_exhausted` tombstone risk a duplicate or unintended launch? | Risk table (section 8): duplicate launch "no (no first launch)", but it "may launch once on its standing approval instead of waiting for `reset`". | Risk table: duplicate launch "Possible but low"; the tombstone "is the one entry whose loss relaxes a launch block". | Risk table: "Bypasses retry refusal; can permit unintended work"; section 2: the exhausted-attempt entry "still blocks a fresh launch". | High |
| X-002 [L3] | Is deleting a launch-free `failed` entry safe? | Section 2: "Dropping it loses only the attempt count and backoff." | Section 2: loss is "the attempt counter restarts at 0". | Section 2: "Always keep. Even after backoff expires, its attempt count affects the eventual refusal." | Medium |
| X-003 [L3] | Is absence from the discovery set adequate evidence for dropping? | Section 2: absent means "closed, unlabelled or unassigned", so `_examine` will not read it. | Section 2 clause 4: complete read, issue not in it. | Section 2: "absence has several causes, not just completion"; rejected as proof. | Medium |
| X-004 [L2] | Should size be exposed in `status`? | Section 4: "No `status --json` key: it would widen the design 10.2 contract". | Section 4: "A `status` field is not added. One channel is enough". | Section 4: adds a `store_size` status object; "Do not add ... audit reason". | Medium |

## Unique Contributions
| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | A | A 24-hour minimum age on a launch-free entry, so a flapping discovery list can reset an attempt count at most once a day. | Medium |
| U-002 | A | `trim_eligible` as the single seam where a later durable completion proof would be added. | Low |
| U-003 | A | A separate `store_trimmed` line (what was removed) beside the over-bound line, plus a design-table row T-16 for the transition. | Low |
| U-004 | B | A written comparison of four ways to retire a `claimed` entry, each rejected with a source reason: a per-issue read is needed, a counter needs a new field and a schema bump, `considered` holds no absence history, a coordinator tombstone needs an owner decision. | High |
| U-005 | B | Corrections: not every claimed entry is read every cycle (the candidate cap applies); the tombstone is itself a launch block; adoption states are `reserved`, `started`, `uncertain`. | Medium |
| U-006 | B | A `TrimReport` carrying size before, size after, dropped issue numbers and an over-limit flag. | Low |
| U-007 | C | Byte-exact threshold tests at 1,048,575, 1,048,576 and 1,048,577 bytes using controlled padding. | Medium |
| U-008 | C | An honesty requirement: an observation-only change must not be presented as the finished size bound, and no empty candidate helper may suggest deletion exists. | High |
| U-009 | C | A lock-held test (a competing holder prevents the save) and a test that repeated identical `consumed_log` times are preserved. | Medium |

## Shared Assumptions
Agreement points found (all three variants): (G1) `claimed` entries are never dropped; (G2) the size is the exact bytes `FileStore.save` writes, and overflow means strictly above 1,048,576; (G3) no trim in dry-run, no schema bump, no compaction; (G4) the work stays in the locked final commit and leaves `consumed_at` and `consumed_log` alone; (G5) no in-flight cap and no sibling items.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | G1 | No durable on-disk proof that a `claimed` entry is finished exists, and creating one (new field, new file, coordinator writer) is outside this change. | STATED (all three; seed brief constraint) | No |
| A-002 | G2, G3 | A store above 1 MiB still loads, saves and launches correctly, so 1 MiB is a soft target and overflow is reported, not enforced. | STATED (A section 4, C section 4) | No |
| A-003 | G1 and C-005 | The acceptance wording "an entry that blocks a second launch" means only entries with `launches == 1`; an entry that never launched may go even though it can block a first launch. | UNSTATED (A and B rely on it; C rejects it) | Yes |
| A-004 | G2 and C-005 | Delivering a bound is worth doing now although the live IronClaude store is 33,465 bytes (3.2 percent of the trigger) and the dominant entry class (`claimed`) stays; the issue's "trimmed above 1 MiB" test is then met only by a synthetic mixed fixture. | UNSTATED (A and B say real stores hold mostly `claimed` entries; none says the criterion is then met only in fixtures) | Yes |
| A-005 | G4 | Size is evaluated only when the final commit saves, and removal needs a complete discovery read (`discovered is not None`); a cycle that saves nothing measures nothing, and a cycle with a failed discovery measures but removes nothing, so an over-limit store can stay over limit across such cycles. (Corrected after Round 1: the first draft said a failed-discovery cycle "never measures"; A and B still measure and warn there, only removal is skipped.) | UNSTATED | Yes |
| A-006 | G2 and C-004 | Writing one over-limit warning on every committing cycle (A, B) cannot crowd useful lines out of the rotating audit log or hide other warnings; the existing per-cycle `discovery_count` warning is the only precedent. | UNSTATED | Yes |
| A-007 | G1 and eligibility | The discovered set is complete whenever it is not None (the discovery read fails closed at 100 results). | STATED (A section 2, B section 2) | No |
| A-008 | A/B eligibility | No person starts a session by hand for a `failed` or exhausted issue without leaving a claim marker (which turns the entry into `claimed`); hand-edited stores are out of scope. | STATED (B risk table only) | No |
| A-009 | G2 | An entry serializes to about 619 bytes, so 1 MiB is roughly 1,700 entries. | STATED (B section 4, from the seed brief; an estimate) | No |

### Promoted shared assumptions (synthetic diff points)

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-003 [L3] | "Blocks a second launch" covers only `launches == 1` entries. | High: decides whether the tombstone and `failed` entries may go at all. | Open |
| A-004 [L2] | Building the bound now is justified and a fixture-only pass of the criterion is acceptable. | High: decides whether to build deletion, observation only, or defer. | Open |
| A-005 [L3] | Size is measured on every saving commit; removal needs a complete discovery read. | Low: an over-limit store is rechecked on the next saving cycle. | Open |
| A-006 [L3] | One warning per saving cycle is acceptable audit-log volume. | Medium: log noise and rotation. | Open |

## Summary
- Total structural differences: 4
- Total content differences: 9
- Total contradictions: 4
- Total unique contributions: 9
- Total shared assumptions surfaced: 9 (UNSTATED: 4, STATED: 5, CONTRADICTED: 0)
- Highest-severity items: C-001, C-005, C-007, X-001, A-003, A-004
- Taxonomy counts (debate points S, C, X, A): L1: 3 (S-001, S-002, C-009); L2: 8 (S-003, S-004, C-003, C-004, C-005, C-008, X-004, A-004); L3: 10 (C-001, C-002, C-006, C-007, X-001, X-002, X-003, A-003, A-005, A-006)
- Reading note: all three variants agree that `claimed` entries stay and that the bound is measured on the exact saved bytes. The real split is whether any entry class may be deleted (A and B: launch-free `failed` and exhausted tombstones; C: none).
