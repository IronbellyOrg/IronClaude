# Merge Log

## Metadata

- Base: Variant 1 (`variant-1-opus-architect.md`, opus:architect), combined score 0.964.
- Executor: merge-executor.
- Plan: `refactor-plan.md` (P-01 to P-20; the "Changes NOT Being Made" table was honoured: no `last_reason` reuse, no detail guard, no saved host or request identity, no `retry_spent`/`retry_result` pair, no `RETRY_SETTLE`, no `abandoned` reply outcome, no "no replay for undiscovered entries", no process-only gate).
- Changes planned: 20. Applied: 20. Partial: 0. Skipped: 0.
- Status: complete; validation passed.
- Timestamp: 2026-12-02.
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/adversarial/merged-output.md`.
- Repo citations kept in the output were re-read on 2026-12-02 in `launch.py`, `cycle.py`, `record.py`, `audit.py`, `first_run.py`, `docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-setup.md`. Orca file citations were not re-read (Orca not run) and stay UNVERIFIED as in the sources.

## Changes Applied

| Change | Status | Where in the output | Provenance tag | Validation |
|---|---|---|---|---|
| P-01 Retry reach | applied | FR-1 (16-item check list, defer and definite-no rules), section 3.1 (recommendation, reach reason, guard-split reason, advocate 2 dissent), section 3.4 `cycle.py` bullet | "FR-1 Base modified per Change P-01 ...", "3.1 Base modified ... per Change P-01" | `cycle.py:854-858`, `874-875`, `1117-1128`, `1135-1137`, `1163-1165`, `1171-1176`, `1214`, `1226-1230` re-read |
| P-02 Eligibility numbers | applied | Section 3.1 (no settle wait; `RETRY_MAX_AGE` 24 h, reason Orca's 24-hour admission age, UNVERIFIED); FR-1 item 12; U6 | "Change P-02" in FR-1, 3.1, 3.2, 5, 6, 8 tags | No `RETRY_SETTLE` left in body text; "settle" occurs only as "settled/settles" (resolve) and in the 3.1 sentence stating the wait is dropped |
| P-03 Spent mark meaning | applied | FR-2, section 3.2 (meaning, stale rule, operation id kept), T-14/T-15 rows, FR-8 "closed" wording | "FR-2 Base modified per Change P-03", "3.2 ... per Change P-03" | No "replayed at" in output; `record.py:634-652`, `cycle.py:1509-1517` re-read |
| P-04 Prompt binding | applied | FR-3, section 3.2 "Prompt binding" with options a (recommended) and b, non-goals note, FR-10, section 7 flag, section 8 risk | "FR-3 Base modified per Change P-04", "3.2 ... per Change P-04" | `cycle.py:1343, 1351, 1547-1559` re-read; first-launch non-goal narrowed to avoid a contradiction |
| P-05 Implement re-arm | applied | FR-15, new section 4.2, OQ-IMPL, section 8 | "Probe INV-030 per Change P-05" | `cycle.py:1016-1025, 1359-1361`, `record.py:758-776, 803-815`, `launch.py:36` (`--stage implement`) re-read; "not verified by a run" stated |
| P-06 Gate constant | applied | FR-10, section 3.4 `launch.py` bullet | "FR-10 Base modified per Change P-06" | Reconciled with P-04 and P-11: the exact difference list also names the migration stamp, the option-a prompt field and the new `status` fields, since these exist with the gate closed |
| P-07 Reply table | applied | FR-5, section 3.3 table and deliberate choices, X-002 departure stated, FR-1 item 3 (Orca id format, `retry_id_unusable`), FR-12 id-equality note | "3.3 Base modified. Reply table replaced per Change P-07" | No `retry_failed`, `retry_id_mismatch` or reply-produced `abandoned` left; `abandoned` appears only for T-9 sweep, T-13 reset and as a negation |
| P-08 Hostile replies | applied | FR-12, FR-3 (argv only from stored values), 3.3 protocol-fault row | "Variant 3 FR-4 and FR-7 merged per Change P-08" | Consistent with 3.3 |
| P-09 One replay per cycle | applied | FR-11 | "Change P-09" | `cycle.py:874-875` re-read |
| P-10 Marker semantics | applied | FR-6 | "FR-6 Base modified per Change P-10" | Consistent with FR-1 item 15 |
| P-11 Legacy entries | applied | FR-13, section 3.2 migration sentence, FR-10, section 8 | "Change P-11" | Stamp described as "closed", never "replayed" |
| P-12 Status | applied | FR-8, section 3.4 `cycle.py` bullet | "FR-8 Base modified per Change P-12" | Four states `pending`, `deferred`, `closed`, `not_possible`; argv suppression only while the gate is on; matches FR-10 and FR-13 |
| P-13 Deadline | applied | FR-7 | "FR-7 Base modified per Change P-13" | `cycle.py:1344-1350` re-read |
| P-14 Day cap, exits, reasons | applied | FR-4 (accepted effect), FR-9, section 3.3 reasons table (kind and exit marked as proposals mirroring `audit.py:94-102`) and cycle fields and streak paragraph | "FR-4 ... per Change P-14", "FR-9 ... per Change P-14" | `audit.py:28-112`, `cycle.py:507-509, 1357, 1364, 1667-1670`, `record.py:734` re-read. Reasons for checks without an existing skip reason are left for the design stage, not invented |
| P-15 Dry run | applied | FR-14, T-14 trigger, 3.4 `cycle.py` bullet, probe test case | "Probe INV-022 per Change P-15" | `first_run.py:272, 276, 300, 304` re-read |
| P-16 Unverified table | applied | Section 5: U1 to U8 kept (U1 adds the prompt count, U5 and U6 consequences adjusted to P-07 and P-02), U9 to U12 added, FU-1 disposable-issue condition | "5 Base modified ... per Change P-16" | Every row stays UNVERIFIED; no Orca fact upgraded |
| P-17 Id-path prerequisite | applied | Section 4.1 (V1 wording, seed-brief correction, Variant 2 step list, success-reply test) | "4.1 ... modified per Change P-17" | `launch.py:76-82, 361-373, 401` re-read |
| P-18 Owner questions | applied | Section 7: Q2 (A, B, C with answer lines and effects; C = not now, W11 unbuilt), OQ-ID, OQ-IMPL, flags for P-04 and X-002 | "7 Base modified ... per Change P-18" | Each answer has its own line saying what it does; nothing assumed answered; Q2 not decided |
| P-19 Test plan | applied | Section 6: variant 1 named cases (settle case removed), variant 3 matrices, variant 2 `test_t14_table`, advocate 3's 16 names, seven probe cases | "6 Base modified ... per Change P-19" | Duplicate names noted as one test, to cut repetition |
| P-20 Documents and files | applied | Section 3.4 with full absolute paths for `launch.py`, `record.py`, `cycle.py`, `audit.py`, `issue-watcher.md`, `issue-watcher-setup.md`; Q2 at line 887 (873 noted as the brief's error); re-read and owner-approval notes | "3.4 Base modified ... per Change P-20" | Design lines 76, 107, 478, 481, 881, 887, 903 and runbook lines 345, 552-562, 769 re-read |

## Post-Merge Validation

### Structural integrity

- Heading hierarchy: one H1; H2 sections 1 to 8 in order; H3 only under H2 (3.1 to 3.4, 4.1, 4.2). No level gaps. Pass.
- V1's numbering is kept. The Implement prerequisite became 4.2 under a renamed section 4 "Prerequisites", so sections 5 to 8 keep V1's numbers.
- FR numbers are contiguous: FR-1 to FR-15. Design FR-015 is named "design FR-015" throughout and defined as different from FR-15.
- Provenance: header comment (base, date, plan) plus 28 `<!-- Source: ... -->` tags on each section or block.
- Style: no em dashes, en dashes or minus signs (0 found). Every internal code is defined in plain words at first use: FU-1, FU-8, NG-5, AC-9, C20, R27, R33, design FR-015, T-1 to T-13 (with T-4, T-6, T-9, T-10, T-13 explained where used), Q2, U1 to U12, OQ-ID, OQ-IMPL, and the variants, advocates and probe. Debate and probe codes (INV, X-, C-, A-, P-) appear only inside the HTML provenance comments.

### Internal references

- Total distinct internal references: 47 (FR-1 to FR-15: 15; U1 to U12: 12; T-1, T-4, T-6, T-9, T-10, T-13, T-14, T-15: 8; sections 3.1, 3.2, 3.3, 4, 4.1, 4.2, 5, 6, 7: 9; Q2, OQ-ID, OQ-IMPL: 3).
- Resolved: 47. Broken: 0. T-1 to T-13 resolve to the design's section 7.4 table, which the output defines. References to "section 7.3" and "section 7.4" are to the design's sections and are labelled as such.

### New contradictions (re-scan)

- `abandoned` after P-07: only in the negation "no reply produces `abandoned`", the T-9 sweep path after a successful replay, T-13 reset, and the test that no reply gives it. No contradiction.
- `RETRY_SETTLE` after P-02: none in body text. The `retry_due` bullet no longer lists it.
- `retry_at` called "replayed at" after P-03: none. FR-8 and FR-13 say "closed".
- Non-goal "no change to the first launch" against P-04: found during the merge and resolved by narrowing the non-goal to the one stated data change.
- FR-10 "only schema number and null keys" against P-11 (stamp) and P-04 option a (filled prompt field): found and resolved by listing those exact differences in FR-10.
- V1 3.4 "argv printed before the retry is spent, labelled automatic retry due" against P-12: replaced by the gate-on suppression rule.
- V1 3.4 "hook in the `launched`/`unknown` branch" against P-01: replaced by the recovery pass.
- Leftover reasons `retry_failed`, `retry_id_mismatch`, `retry_refused_failed`: none.
- Result: no unresolved contradiction.

## Summary

- Planned: 20
- Applied: 20
- Partial: 0
- Failed: 0
- Skipped: 0
- Validation: passed (structure, 47 of 47 references resolved, no new contradictions left).
