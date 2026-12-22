# Merge Execution Log

## Metadata
- Base: Variant A (persona architect), `blind/variant-A.md`
- Executor: merge-executor agent
- Changes applied: 11 of 11 planned
- Status: success
- Timestamp: 2026-12-22
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/adversarial/merged-output.md`

## Changes Applied

### Change 1: Narrow the removal set to `failed` only; protect the tombstone
- **Status**: Applied
- **Source**: Variant C, Section 2 (every state kept, tombstone blocks a fresh launch); Round 2 consensus (R2-A and R2-B, D1)
- **Target**: Base, Sections 1 (items 1, 2, 7), 2 (clause table, `abandoned` bullet, open question 2), 3 (`trim_eligible`), 6 (REQ-W13-003, 004), 7 (eligibility test), 8 (tombstone row)
- **Before**: `failed` and the `attempts_exhausted` tombstone were removable; the risk table called dropping the tombstone an owner-visible change
- **After**: clause 1 is `state == "failed"`; every `abandoned` entry stays; the tombstone is named as a launch block (`cycle.py:1643-1644`) in sections 1, 2, 6 (REQ-W13-004), 7 and 8; the reopen paragraph (2.2) says the first-launch statement is not true of the tombstone
- **Provenance tag**: `<!-- Source: Base (original, modified) — per Changes #1, #2 and #7 -->` and the section 2 and 2.2 tags
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (all 14 lines that mention "tombstone" re-read; none is in a removable list)

### Change 2: Replace the 24-hour clause with `record.backoff_elapsed`
- **Status**: Applied
- **Source**: Round 2 consensus (R2-A D2, R2-B D2, R2-C D2); INV-005, INV-011
- **Target**: Base, Section 2 (clause table row 5), Section 3 (`TRIM_MIN_AGE`, `trim_eligible` signature), Section 6 (REQ-W13-003), Section 7 (keep-recent test)
- **Before**: `now - updated_at >= 24 h` clause and a `TRIM_MIN_AGE` constant
- **After**: clause 3 calls `record.backoff_elapsed(entry, now)` after the state check (it raises for any state but `failed`, `record.py:633-634`); boundary test at `updated_at + 10 minutes` minus one second and exactly at it; the commit-time clock read (`cycle.py:2154`) is controlled by tests; the old clause survives only in the section 9 "Rejected designs" line
- **Provenance tag**: `<!-- Source: Base (original, modified) — per Change #1 (tombstone protected) and Change #2 (Round 2 consensus: backoff predicate) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 3: One `store_size_limit` warning with a complete audit surface
- **Status**: Applied
- **Source**: Variant B, Section 4; Round 2 consensus (R2-A D3, R2-C D3); INV-018
- **Target**: Base, Section 3 call-site block, Section 4, Section 6 (REQ-W13-011, 012), Section 7 (audit test)
- **Before**: two warnings (`store_trimmed`, `store_over_bound`) with `trimmed` and `store_bytes`
- **After**: one reason `store_size_limit`, integer keys `store_bytes` and `trimmed_entries`, appended after `save` returns when the size before the trim is above 1,048,576 (call-site condition `removed or size > limit`, with the equivalence stated); audit surface list covers `REASON_TABLE` (`audit.py:121-126`), key set (`395-408`), `_TYPES` (`412-437`), `_RULES`, `warning_line` (`641-656`) and the pins in `tests/issue_watch/test_audit.py` (263-298); the crash path of a malformed line is explained; no `status` key, no stored throttle; full-cycle test asserts a valid warning line followed by the cycle line
- **Provenance tag**: `<!-- Source: Variant B (persona refactorer), Section 4 — merged per Change #3 (INV-018) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: API shape and the type of `discovered`
- **Status**: Applied
- **Source**: Base, Section 3 (`now` passed in); Variant B, Section 3 (`serialize_store`); Round 2 (C-003); INV-007, INV-008
- **Target**: Base, Section 3 (code block and bullets), Section 6 (REQ-W13-001, 005, 006, 007)
- **Before**: `serialize`, `trim_entries(doc, discovered, now, limit)` with `Iterable[int] | None`, and `trim_eligible` called "the single seam"
- **After**: `serialize_store`, `trim_store(doc, discovered, now, limit=STORE_SIZE_LIMIT) -> tuple[StoreDoc, tuple[int, ...], int]` with `frozenset[int] | None`; no report type; `trim_eligible` is an internal predicate; the call site builds `frozenset(i.number for i in self.discovered)`; an empty read counts as complete
- **Provenance tag**: `<!-- Source: Base (original, modified) — per Change #4 (`serialize_store` from Variant B; INV-007, INV-008) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 5: Merge the test plan
- **Status**: Applied
- **Source**: Variant C, Section 7 (byte-exact stores, duplicate timestamps); Variant B, Section 7 (round trip); R2-C D5; INV-001, 002, 007, 008, 010, 011, 018, 023
- **Target**: Base, Section 7 tables and Section 6
- **Before**: 20 tests (11 record, 7 cycle, 1 discover, 1 audit)
- **After**: 26 tests (12 record, 12 cycle, 1 discover, 1 audit) plus the retained existing lock test. Added: byte-exact stores at 1,048,575, 1,048,576, 1,048,577 bytes (each with an eligible entry, padded through `launch_cwd`, loaded via `FileStore.load`), backoff boundary, discovery guard with empty read, full-cycle survival of a discovered past-backoff `failed` entry, multi-cycle attempt-count test, clock-rollback test that pins the documented behaviour, paired first-returning-cycle test narrowed to a fixed clock, duplicate `consumed_log` timestamps, validate-and-load round trip. The competing-lock test is not added (existing lock test cited)
- **Provenance tag**: `<!-- Source: Base (original, modified) — per Change #5 (Variant C, Section 7; Variant B, Section 7; INV-001, 002, 007, 008, 010, 011, 018, 023) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 6: Failed-write wording and the save order
- **Status**: Applied
- **Source**: Variant C, Section 7 and Factual errors 1; R2-A section 1 item 7; R2-B section 1 item 6
- **Target**: Base, Section 3 (paragraph after the call-site block, now 3.3), failed-write test row
- **Before**: a failed save "keeps the old file" without limit
- **After**: the temporary file, sync, atomic replace, then `chmod` and directory sync (`record.py:454-456`; `swarm/atomic.py:22-38`); a failure before the replace keeps old bytes and logs no warning; a later failure can leave a trimmed file with no warning line; no whole-save rollback promised (REQ-W13-016); the test patches `write_prepared_bytes` to raise before the replace
- **Provenance tag**: `<!-- Source: Base (original, modified) — per Change #6 (Variant C, Section 7) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: Delivery and honesty wording
- **Status**: Applied
- **Source**: Variant C, Section 6 (REQ-010) and Section 8; Variant B, REQ-013 and 014; R2-A, R2-B, R2-C D4; INV-001, 002, 017, 022
- **Target**: Base, Section 1 (item 7), Section 6 (REQ-W13-015 and added requirements), Sections 5, 8, 9
- **Before**: REQ-W13-015 said FU-11 is "done by issue 821"; no pull request requirement; no owner-visible limits except the tombstone
- **After**: REQ-W13-018 (`Refs`, never `Fixes`, with the exact sentence naming `claimed`, `launched`, `unknown`, `abandoned`, tombstone, synthetic store); REQ-W13-019 (three owner-visible limits: attempt-count restart, clock not going backwards, removed issue numbers not logged); the same three limits appear in section 5; REQ-W13-020 (T-16 in section 7.4, not 7.5; FU-11 "partly built by issue 821 ..."; follow-up named, not filed); REQ-W13-021 (MUST NOT list)
- **Provenance tag**: `<!-- Source: Base (original, modified) — per Changes #1, #2 and #7 -->` (section 1) and `<!-- Source: Base (original, modified) — per Changes #7 and #10 (INV-001, INV-002, INV-022) -->` (section 5)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 8: Add the "why `claimed` entries are never trimmed" analysis
- **Status**: Applied
- **Source**: Variant B, Section 2 ("Why claimed is never dropped", options a to d) and Corrections; Variant C, Section 5 (completion evidence)
- **Target**: Base, new subsection 2.1; Base "Corrections to the seed brief"
- **Before**: one bullet saying no on-disk completion proof exists
- **After**: options (a) to (d) each with a source reason; the behavioural argument (`cycle.py:1615-1628`, `predicates.py:605-607`); completion evidence from `approval_record.py:44-45` and `complete.py:425-469`; corrections list merged (audit.py touched, discovery fails closed at 100 and `discovered` stays `None` on failure, `unknown` replayed without a discovery filter, candidate cap, tombstone is a launch block, approval states are not completion states)
- **Provenance tag**: `<!-- Source: Variant B (persona refactorer), Section 2 ("Why claimed is never dropped") and Variant C, Section 5 — merged per Change #8 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 9: Risk table with probability and impact
- **Status**: Applied
- **Source**: Base Section 8 (Guard column); Variant C, Section 8; INV-001, 002, 008, 018, 022
- **Target**: Base, Section 8
- **Before**: 5-column table (duplicate launch, hidden claimed work, lowered day cap, Guard) with no probability
- **After**: columns Risk, Probability (Low, Medium or High with a one-line basis), Impact, Guard and test; 12 rows covering every risk the plan lists (spawn started, protected state let through, `failed` removed in backoff, attempt-count restart, clock rollback, `discovered` type error, malformed warning, audit volume, empty or failed discovery read, trim outside lock or in dry run, stored-field creep) plus the over-claim row
- **Provenance tag**: `<!-- Source: Base (original, modified) — per Change #9 (Variant C, Section 8; INV-001, 002, 008, 018, 022) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 10: Correct the base's citations and facts
- **Status**: Applied
- **Source**: Both qualitative passes (A CORR-1); R1 and R2 factual-error lists; INV-025; R2-B section 1 item 7
- **Target**: Base, Sections 2, 3, 5, 7
- **Before**: helpers cited at `test_record.py:2651-2663`; stop on truncated read cited at `cycle.py:1333`; design:545 cited for the equivalence
- **After**: `entry_raw` `:88`, `doc_of` `:1017`, `doc_in` `:1030`, `tmp_state` `conftest.py:250` (each re-checked in the source); the stop is `cycle.py:1331` and the assignment `1333`; `mark_pending` writes `record.py:662-675`; the equivalence is cited to `cycle.py:1645` and limited to the moment of the decision
- **Provenance tag**: `<!-- Source: Base (original, modified) — per Changes #1 and #10 (INV-025) -->` and the intro tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 11: Re-estimate the effort
- **Status**: Applied
- **Source**: Base Section 10; R2-B (about 10 h); Variant C Section 10
- **Target**: Base, Section 10
- **Before**: 10.25 hours
- **After**: 11.75 hours (record 1.5, cycle 0.5, audit 1.0, test_record 3.0, test_cycle 3.5, test_audit and test_discover 0.75, design 0.5, lint and full run 1.0); the claim summary's 5 hours is noted; no schema migration, so the complex classification does not apply
- **Provenance tag**: `<!-- Source: Base (original, modified) — re-estimated per Change #11 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (rows sum to 11.75)

### Notes on execution
- Citations I did not copy from a source were re-checked in the worktree before use: `warning_line` at `audit.py:641-656`, `backoff_elapsed` at `record.py:628-635`, the test helpers, `test_audit.py:263` (`len(REASON_TABLE)`), `_run` and `_seed_doc` in `test_cycle.py`, `MAX_CANDIDATES` at `cycle.py:34`, design `7.4` and FU-11 at line 905. All other citations are copied from the sources unchanged.
- The first full draft ran about 5,500 words, so a condensing pass was applied (shorter provenance tags, shorter test and risk cells, two bullets dropped: the "saving cycles only" bullet from section 3.3 and the citation-fix bullet from the corrections). No hard-rule content was dropped. Final length: about 3,830 words of prose, tables included and provenance comments excluded (4,328 by a raw `wc -w`).
- One risk row of the plan's list ("a trimmed file lands without its warning") was folded into section 3.3 and REQ-W13-016 instead of the risk table.

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: ✅ one `#` title; `##` for sections 1 to 10 and "Corrections to the seed brief"; `###` only under sections 2, 3 and 7 (2.1, 2.2, 3.1 to 3.3, 7.1 to 7.3); no level is skipped
- Section ordering: ✅ the base's order 1 to 10, then the corrections section; the new subsection 2.1 sits after the state-by-state list, as the plan requires
- Document flow: ✅ reads as one specification; no diff markers or change lists in the body. Provenance: 3 header comments and 16 `<!-- Source: ... -->` tags, one before every section or significant block
- Stub check: ✅ no stub placeholder remains in either file

### Internal References
- Total references: 25 (5 pointers to sections of this document: 2.1 twice, 2, 4, 5; 18 distinct requirement ids cited in section 7; 2 pointers to design section 7.4, which is in the design file, not this document). Requirement ids also cited in sections 1 and 8 (004, 005, 009, 012, 018, 019, 021) are among the 21 defined
- Resolved: 25 of 25
- Broken: 0
- Requirement ids: REQ-W13-001 to 021 defined in section 6, contiguous, each tagged MUST, SHOULD (020) or MUST NOT (004, 021); every id used in section 7 (001 to 017 and 019) is defined; REQ-W13-018, 020 and 021 are delivery or scope requirements checked by review, not by a code test
- Hard-rule greps on `merged-output.md`: model and vendor names, 0 hits; `24.hour|TRIM_MIN_AGE|TrimReport|store_trimmed|store_over_bound`, 1 hit (the section 9 "Rejected designs" line, which says they were rejected); `Fixes` appears only in "never `Fixes`" and "not `Fixes`" phrases

### Contradiction Re-Scan
- New contradictions introduced: 0
- Details: checked that no section lists `attempts_exhausted` or any `abandoned` entry as removable (sections 1, 2, 6, 7, 8 and 9 agree); no 24-hour clause or age constant is used in the rule, tests, requirements or effort; exactly one warning reason, `store_size_limit`, with keys `store_bytes` and `trimmed_entries`, in sections 1, 3.2, 4, 6, 7 and 8; the warning condition ("size before the trim above 1,048,576") is the same in sections 1, 3.2, 4 and REQ-W13-011; test counts in section 10 (12 and 12) match section 7; effort rows sum to 11.75; the day-cap boundary uses "24 h" only for the day-cap window, never as a trim clause

## Summary

- Total changes planned: 11
- Successfully applied: 11
- Failed: 0
- Skipped: 0
- Deviations from the plan's wording: none in substance. Two plan points were handled as follows: the "trimmed file lands without its warning" risk is documented in section 3.3 and REQ-W13-016 rather than as a risk-table row; the first draft was condensed to fit the length target (see Notes on execution)
- Merge validation checklist of the plan: item 1 ✅ (no `attempts_exhausted` row in any "may be removed" list), item 2 ✅ (no 24-hour clause or `TRIM_MIN_AGE` in the rule; one rejection note), item 3 ✅ (exactly one warning reason), item 4 ✅ (ids contiguous and defined), item 5 ✅ (no model or vendor name)
- Post-merge validation: PASS
