# Round 1 advocate statement: Variant 1 (opus, architect)

Code re-read for this round (2026-12-03): `sweep/report.py:18-21,76-85,809-927`, `sweep/models.py:226-252`, `sweep/classify.py:922-969`, `observe/adapter.py:25-59`, `observe/export.py:55` (grep). No `orca` command was run.

## Position summary
V1 is the smallest additive contract with the cleanest extension path: v1 keys stay, new facts go in one place, the observer stays read-only with stable ids as its only scaffolding, and every Orca claim carries VERIFIED/UNVERIFIED. Re-reading the code shows two V1 facts were wrong (the `safety_net` meaning and the `phase` source), so I concede those and propose merges for them.

## Steelman
**V2 (analyzer).** Its best point is the root cause: item 1 is not a format question but "may the observer read one file the sweep wrote" (V2 section 1). It gives the owner a four-letter answer (V2 section 7), a blocked-items table with a fallback for each (V2 section 5), and a rule that a failed read leaves every Orca fact untouched (FR-9). It is the most honest about what stays unknown. It is right to keep item 7 to facts only and to treat a missing watcher source as "unavailable", not as healthy.

**V3 (backend).** Its best point is that a file contract between two processes is a trust boundary: atomic publish (FR-27), no symlinks (FR-40), a size limit (FR-28), no mixed snapshots (FR-12), and question bodies kept out of exports (FR-36, FR-37). Per-field provenance (FR-7, FR-8) makes "every fact names its source" checkable. Its caution about guessing links is principled, and its step model (FR-19 to FR-23) is the only one that says step success never implies approval.

## Strengths claimed
1. **Evidence discipline.** E1-E12 each carry file:line or UNVERIFIED (V1 section 0). This meets the success criterion "every Orca claim marked" (`seed-brief.md:37`) more fully than V3's six-line list.
2. **Additive, house-style contract.** It follows the `asks` precedent (`report.py:882`, schema still `JSON_SCHEMA_VERSION` 1) and adds a key-and-type survival test (FR-4, V-4). That test is the guard that keeps v1 readers working, such as the ask relay that reads `project_key` (`report.py:903-907`).
3. **Extension scaffolding without dead code.** A future Orca verb is exactly one template beside `adapter.py:29-32`, and `FORBIDDEN_PREFIXES` (`adapter.py:34-50`) never shrinks (FR-12, V-8). Read-only keeps stable ids only (V1 section 4), so whatever #727 decides, no code is thrown away.
4. **The boundary change is its own question.** V1's follow-up question (U-001) separates "which format" from "may the observer read a local file". The owner can then accept one and refuse the other.
5. **No advice generator.** Item 7 (a) keeps item 2's summary factual. The sweep "recommends nothing", and a text generator in the view would create the product logic #727 must rule on first.

## Weaknesses identified in others
1. **V2 FR-4 contradicts V2 section 2.3.** Section 2.3 says the view shows facts "verbatim ... no new sentence", yet FR-4 adds a free `summary` string with no named writer or source.
2. **V2 FR-6 asks for a `steps` list with no producer.** V2 section 5 admits that "the step list and its source are not defined". It specifies a contract field that nothing fills.
3. **V2 drops `safety_net`.** The code says that key was added "so a lapsed monitor shows on the dashboard as well as in the report" (`report.py:18-21`). Leaving it out throws away a fact the sweep already exports for this exact screen.
4. **V3 FR-9 turns a known per-row state into a total outage.** The sweep already handles duplicate dispatch ids per row with a note (`classify.py:553-568`, `944-945`). Invalidating the whole snapshot would blank the dashboard just when something is wrong.
5. **V3 FR-13 bans branch-derived issue links, and FR-16 requires PR links, but neither names a source.** Item 3 ends up empty on both counts, while the house branch pattern `<login>/issue-<N>` is a deterministic fact.
6. **V3 FR-34 sets a 45-second stale limit, but nothing runs the sweep that often (A-003).** In practice every sweep fact would show as stale.
7. **V3 item 7 (b) adds a generator (FR-24).** The "Suggestion only" disclaimer (FR-25) does not remove the risk of wrong advice, and in the two-way future it pre-empts #727's choice of action labels.
8. **V3's read-only (b) has no content.** C-6 says "prepare" authorizes nothing, so (b) differs from (a) only in its label, and it invites scope creep.
9. **V3's size works against maintainability.** It has 40 FRs and 14 checks for a display feature (S-001), and every rule is a test that someone must keep up.

## Concessions
- **`safety_net` is not the sweep's scan.** `last_scan_at` is when the **ask relay** last finished a complete scan, and `limit_seconds` is the ask delivery limit (`report.py:18-21`, `919-925`). V1's label "last sweep scan" (FR-11) and its stale threshold (FR-7) are both wrong. Fixed in C-004 and X-004 below.
- **`phase` is never set.** No sweep code assigns it; it keeps the default "unknown" (`models.py:240`; there is no `phase=` in `classify.py:925-942`). V1 FR-8 would therefore render every step as unknown, so V1 has no real step source.
- **FR-1's `session_id` is misnamed.** For Orca rows `SessionRow.id` is the dispatch id (`classify.py:926`), and `row_id` already holds `orca:<dispatch>` (`classify.py:934`). The observer carries `dispatch_id` (`export.py:55`). The join should use the existing `row_id` and needs no new key, still subject to V1 V-2.
- **V1 is inconsistent about grouping.** Section 1 promises one namespace per row, but FR-1 to FR-3 add flat keys.
- **V1 has no integrity rules and no failed-read rule.** I adopt V3 U-007 (a subset) and V2 U-006.

## Shared assumptions
- **A-003: QUALIFY.** This is a real gap, but not an owner blocker. The spec must name who runs the sweep and how often (cron or the coordinator) and must show the age of `collected.end`. Without a runner, the facts show as stale rather than wrong.
- **A-004: QUALIFY.** The JSON already carries `scope.runs` and `scope.root` (`report.py:822-826`). The observer should compare those with its own Runs and mark a worker outside them as "unknown (outside sweep scope)".
- **A-005: REJECT.** Parity is unproven. The report prints the dimensions (`report.py:582`) and has sections that no one has mapped to JSON keys. A V-check must map each report section to a key, or "same facts" must be narrowed.

## Per-point table
| Point | Preferred | Evidence |
|---|---|---|
| S-001 | MERGE: V1/V2-sized core plus a V3 integrity subset (atomic publish, regular file only, size limit, failed read shows unavailable) | V3 FR-9 conflicts with `classify.py:944-945`; V2 FR-9 and V3 FR-27/28/40 are cheap and real |
| S-002 | V1 | E1-E12 VERIFIED/UNVERIFIED with file:line meets `seed-brief.md:37` |
| S-003 | MERGE: V1 lettered lines per decision plus V2's one-line package answer | `seed-brief.md:35` asks for a one-line answer; V2 section 7 gives one |
| C-001 | V1 | The summary is composed from `class`, `rule` and `evidence` (`report.py:841-844`); no writer exists for V2 FR-4 or V3 FR-15 text |
| C-002 | MERGE: V2's `steps` list shape (name, state, closed state set incl. unknown) filled only from a named source; until then show `lifecycle` text | `phase` is never set (`models.py:240`); `lifecycle` is set (`classify.py:935`) |
| C-003 | MERGE: one namespaced per-row object (V3's idea) holding V1's fields; provenance stays at the existing top-level `sources` | Extension without top-level sprawl; `sources[].coverage` already exists (`report.py:829-837`) |
| C-004 | V2 | Age from `collected.end` against a declared limit; V1's `limit_seconds` is the ask delivery limit (`report.py:18-21`), and V3's 45 s assumes a cadence no one runs |
| C-005 | V1 | PR link null until a source is verified; V3 FR-16 names no source |
| C-006 | V1 | The worktree path is a sweep fact a person can use (`report.py:860`); a session id alone is opaque |
| X-001 | V1 | The sweep "recommends nothing"; V3 FR-24 adds new advice logic ahead of #727 |
| X-002 | MERGE: issue number only from `<login>/issue-<N>` (V2 pattern), labelled "from branch name" (V3's provenance concern) | Deterministic house naming; V3's ban leaves item 3 empty |
| X-003 | V1 | V3 C-6 makes (b) contentless; V1's "stable ids only" is testable and costs nothing |
| X-004 | MERGE: show `safety_net` under its true name, "ask relay: last complete ask scan" plus lapsed, and list watcher state as unavailable (V2) | `report.py:18-21` added the key for the dashboard; calling it watcher or sweep state would be invented |
