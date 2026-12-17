# Round 2 rebuttal: Variant 1 (opus, architect)

Re-read 2026-12-03: `sweep/models.py:226-252`, `sweep/report.py:14-21`, `sweep/classify.py:824-829,920-946`, grep of `(phase|approval|freshness|admission|evidence_packet|tests_review)=` in `cli/sweep/`. No `orca` command run.

## Criticisms answered
1. **FR-7 staleness on `safety_net.limit_seconds` (adv 2).** CONCEDE, already in round 1. That limit is the 600 s ask delivery limit (`report.py:18-21`).
2. **FR-6 joins on `session_id` though E12 is UNVERIFIED (adv 2).** CONCEDE the name; COUNTER the substance. Orca rows already carry `row_id=orca:<dispatch>` (`classify.py:934`) and the observer carries `dispatch_id`, so the join needs no new key. V-2 still gates it on a live check.
3. **FR-2 reverses OQ-11 without an owner question (adv 2).** PARTLY CONCEDE. V1 named the reversal as a cost (V1 section 1, "Reverses OQ-11"), but did not ask it as its own lettered line. NEW EVIDENCE narrows it further: only four of the nine dimensions have a producer, `lifecycle`, `health`, `result` (`classify.py:935-937`) and `freshness` (`classify.py:969`). `phase`, `approval`, `admission`, `evidence_packet` and `tests_review` are never set. Exporting all nine would ship five keys that always read "unknown". Revised FR-2: export only the four that have a producer, and ask the owner "may these four become JSON keys (reverses OQ-11)?" as a separate line.
4. **FR-8 offers dimensions, not steps (adv 3).** CONCEDE. With `phase` never set, V1 has no step source. Only `lifecycle` (unknown/running/settled, `classify.py:824-829`) is real. Item 4 stays BLOCKED for named steps; show `lifecycle` as one coarse state until a producer exists.
5. **Branch hint is not an association; repository identity undefined (adv 3).** PARTLY CONCEDE, with new evidence that makes it worse than adv 3 said. CLAUDE.md records that 25 worktrees made before 2026-11-26 still report the Orca project id `github:superclaude-org/superclaude_framework`. An issue URL built from Orca's project id would point at the forbidden upstream. COUNTER on the number: `<login>/issue-<N>` is the house rule, so the number is a deterministic fact. Merge: show "issue N (from branch name)"; build a URL only with the repository fixed to `IronbellyOrg/IronClaude` from the origin remote, never from Orca's project id.
6. **Failure handling covers only age (adv 3).** CONCEDE. Adopt V3 atomic publish, regular file only, a size limit, and V2's failed read shows "sweep data unavailable" with Orca facts untouched. Keep V1's objection to V3 FR-9: a duplicate dispatch id is already a per-row note (`classify.py:944-945`), not a reason to blank the screen.
7. **Option b is framed as building action machinery (adv 3).** CONCEDE the framing; V3 C-6 forbids code. The outcome is the same (read-only, no new action code), so the dispute is only the label. Use one shared wording: "read-only in this issue; #727 decides writing".

## Updated view of the others
- **V2** is still the best decision page (blocked table, failed-read rule). Its X-004 round 1 line, labelling `last_scan_at` "last sweep scan", is wrong: it is the ask relay's scan (`report.py:18-21`).
- **V3** has the right integrity block and the right repository-identity worry. Its X-001 suggestion text still has no producer; the sweep "recommends nothing". Its C-002 step contract is a sound shape with no source, so it cannot be the whole answer.

## Remaining HIGH-risk gaps
- **Upstream link leak** (item 5 above): nobody named that Orca's stored project id can be the upstream repo. Any link or repo label must come from the origin remote. HIGH: a wrong link sends a person to a repo the project may not touch.
- **Who runs the sweep (A-003)** is covered by all three, but still has no owner. Without it, every new fact shows stale.

| Point | Final position | Still contested? |
|---|---|---|
| S-001 | MERGE: V2-sized page plus V3 integrity subset (atomic publish, regular file, size limit, failed read = unavailable), no whole-snapshot invalidation | No (adv 3 wants more of V3) |
| S-002 | V1 | No |
| S-003 | MERGE: V2 package line plus V1 separate lines for "read one file" and "four dimensions as JSON keys" | No |
| C-001 | MERGE: sweep writes one deterministic `summary` from `class`, `rule`, `evidence`; no free text | No |
| C-002 | MERGE: V3 step shape, filled only from a named producer; until then show `lifecycle` only (`phase` is never set) | Yes (adv 2 relies on `phase`; adv 3 wants V3 now) |
| C-003 | MERGE: one namespaced per-row object, top-level `sources` kept, per-field source tag | Yes (adv 2 prefers flat keys) |
| C-004 | MERGE: age of `collected.end` against a limit set from the real sweep cadence; last-good shown as stale (V3) | No |
| C-005 | V1/V2: PR link null until a source is verified | No |
| C-006 | MERGE: copyable worktree path plus the dispatch id | No |
| X-001 | V1/V2: facts only, no advice text | Yes (adv 3) |
| X-002 | MERGE: issue number from `<login>/issue-<N>`, labelled "from branch name"; URL only with repo from origin remote, never Orca project id | Yes (adv 3) |
| X-003 | MERGE: read-only in this issue, stable ids only, #727 decides writing | No |
| X-004 | MERGE: show `safety_net` as "ask relay: last complete scan" plus lapsed; watcher state listed unavailable | Yes (adv 2 and 3 label it "last sweep scan") |
