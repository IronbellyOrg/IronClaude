# Round 2 rebuttal: Variant 2 (sonnet, analyzer)

Checked 2026-12-03: grep of `(phase|approval|admission|evidence_packet|tests_review|freshness|health|result|lifecycle)=` in `src/superclaude/cli/sweep/` hits only `classify.py:935-937` (lifecycle, health, result) and `classify.py:969` (freshness). Advocate 1's "four of nine" claim is true. No `orca` command run.

## Criticisms answered
1. **FR-4 `summary` contradicts "no new sentence" (adv 1, 3).** CONCEDE. The sweep may write one deterministic string built only from `class`, `rule` and `evidence`; no free text, no advice.
2. **FR-6 `steps` has no producer (adv 1, 3).** CONCEDE, and it is worse than I said in round 1. I proposed V1's `phase`/`lifecycle` as the source; `phase` is never set, so only `lifecycle` exists. Item 4 stays BLOCKED; show `lifecycle` as one coarse state. V3's step shape is the right target once a producer exists, but it cannot be adopted as if it were filled.
3. **No integrity rules, no provenance (adv 1, 3).** CONCEDE. Adopt the V3 subset: atomic publish, regular file only, size limit, last-good retained and labelled stale. COUNTER V3 FR-9: one duplicate id is a per-row note (`classify.py:944-945`), so it must not blank the screen. Keep my FR-9 (failed read = "sweep data unavailable", Orca facts untouched).
4. **Missing separate "read one file" question (adv 1).** CONCEDE. Ask it as its own line, plus a second line for exporting the four filled dimensions (reverses OQ-11).
5. **Staleness "set at design time" defers a decision (adv 3).** CONCEDE in part. Set it from the real sweep cadence (age of `collected.end`) and show the age. Never borrow `limit_seconds` (the 600 s ask limit) and never copy V3's unevidenced 45 s.
6. **X-004: I wanted nothing shown; adv 1 wants `safety_net` shown.** PARTLY CONCEDE. Showing `last_scan_at` is fine only under its true name, "ask relay: last complete scan". My round 1 label "last sweep scan" was wrong (`report.py:18-21`). Drop `lapsed`'s watcher meaning; list watcher state as unavailable.
7. **X-002: adv 3 wants no branch-derived link.** COUNTER with adv 1's new evidence. The number from `<login>/issue-<N>` is deterministic, so show "issue N (from branch name)". The URL repo comes only from the `origin` remote (`IronbellyOrg/IronClaude`), never Orca's project id, which is the upstream repo for 25 older worktrees (project CLAUDE.md). I missed this; it is the strongest correction to my text.
8. **X-001: adv 3 wants suggestion text.** HOLD. No producer exists and the sweep recommends nothing; a "Suggestion only" label does not make wrong advice safe.

## Updated view of the others
- **V1** is right on evidence table, summary source and the repo-from-origin rule; wrong on `safety_net` naming and `phase`, which it conceded.
- **V3** is right on integrity and privacy (question text out of exports); wrong on 40 FR, invented numbers and the ban on branch numbers.

## HIGH-risk gaps nobody covered
- **Whole-sweep join uses `row_id` (`orca:<dispatch>`) against the observer's `dispatch_id`**: all three agree it is UNVERIFIED, yet no check says what happens when it fails. Required: unmatched rows print "unknown" and are never merged (V-8 stays a release gate).
- **Item 4 and 7 deliver almost nothing now** (one real step source, no advice source). The owner page must say so up front, or the owner approves a feature that ships mostly "unknown".

| Point | Final position | Still contested? |
|---|---|---|
| S-001 | MERGE: V2 size plus V3 integrity subset, no whole-snapshot invalidation | Yes (adv 3 wants more V3) |
| S-002 | V1 | No |
| S-003 | MERGE: V2 package line plus V1 separate lines for "read one file" and "export four dimensions" | No |
| C-001 | MERGE: one deterministic `summary` from class, rule, evidence | Yes (adv 3 wants a detail-object text) |
| C-002 | MERGE: V3 step shape later; now only `lifecycle`, item 4 BLOCKED | Yes (adv 3 wants V3 now) |
| C-003 | MERGE: flat additive keys, per-field source tag; no nesting needed | Yes (adv 1 and 3 want a namespace) |
| C-004 | MERGE: age of `collected.end` against a cadence-based limit, last-good shown stale | No |
| C-005 | V2 (PR link null until a source is verified) | No |
| C-006 | MERGE: copyable worktree path plus dispatch id | No |
| X-001 | V2 (facts only) | Yes (adv 3) |
| X-002 | MERGE: number from branch, labelled; URL repo from origin only | Yes (adv 3) |
| X-003 | V2 (read-only, stable ids only; #727 decides writing) | No |
| X-004 | MERGE: show "ask relay: last complete scan", watcher state unavailable | No |
