# Coverage matrix: UC-1 pre-execution, spec vs tasklist (issue 821, stage 2)

- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md (54 lines)
- Tasklist: /home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md (210 lines, 12 tasks, 7 phases)
- Algorithm: /home/coder/.claude/skills/sc-reflect-protocol/refs/coverage-mapping.md

## Header block

```yaml
parsed_count: 3            # REQ-821001, REQ-821002, REQ-821003
parsed_matched: 3          # all three by exact token; REQ-821002 and REQ-821003 only by the "Covers:" tag of Task 12 (not built, by design)
inferred_count: 19         # INF-001 .. INF-019
inferred_matched: 6        # containment >= 0.6: INF-004, 005, 011, 014, 017, 018
union_total: 22
union_matched: 9
coverage_pct: 1.0000       # parsed only (3 / 3)
coverage_pct_union: 0.4091 # 9 / 22
unmapped_requirements: []
unmapped_requirements_union: [INF-001, INF-002, INF-003, INF-006, INF-007, INF-008, INF-009, INF-010, INF-012, INF-013, INF-015, INF-016, INF-019]   # 13 rows
S_dev_density: 0.5909      # 13 unmapped union rows / 22 union rows; missing_implementations_count counted 0 (no abstract symbol is added; the Store protocol keeps its methods)
S_dev_density_manual: 0.1364   # 3 / 22 after reading the unmapped rows by hand (INF-002, INF-009, INF-015 are only partly covered; see section 4)
S_scope: 12                # tasks (7 phases)
S_domains: 3               # code, tests, docs (no infra, no config path)
inferred_gt_parsed: true   # 19 > 3, so the parse-density guard fires (coverage_degraded: parsed-sparse)
```

Reading: the spec is prose; its only ID-shaped tokens are the three REQ-82100n criteria of the issue, so Pass 1 is thin and the deterministic density is high (0.5909, above the 0.20 line) for a structural reason. By hand only three rows are not fully covered, and none is wholly absent.

## 1. Pass 1: regex extraction (authoritative for labelled IDs)

Regex: `\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b`, applied to `source.md` (the spec has no fenced code block, so nothing was skipped; no range token occurs). Tokens found: `source.md:49` REQ-821001, `:50` REQ-821002, `:51` REQ-821003, `:54` REQ-821002 and REQ-821003 again (the note under the criteria block). No `FR-33`-style token matches, because `\b` does not fall between `F` and `R`.

| Parsed ID | Spec lines | Span (owner of the ID) | Note |
|---|---|---|---|
| REQ-821001 | 49 | list item, line 49 | W13: bound finished tombstone entries once the store passes 1 MiB; done when a store seeded above 1 MiB with finished entries is trimmed without losing any entry that blocks a second launch; watch-out about an in-flight cap |
| REQ-821002 | 50, 54 | list item line 50; inline note line 54 | W14: check-config refuses a state folder that is not on a local disk. The issue summary (line 54) says it is not part of this work |
| REQ-821003 | 51, 54 | list item line 51; inline note line 54 | W15: update the owner runbook after the live test. Same line-54 note |

parsed_total (distinct IDs) = 3. Span lines used for the Pass 2 drop rule: 49, 50, 51, 54. The plan side (same regex over the tasklist): `REQ-821001` at plan lines 31, 47, 66, 83, 98, 112, 129, 147, 160, 172, 187; `REQ-821002` and `REQ-821003` at line 202 (Task 12); `T-13`, `T-16` to `T-19` at lines 189 and 192 (design-document row names, not spec requirements).

## 2. Pass 2: inferred requirements (whole spec body read)

I read all 54 lines of `source.md`. Every quote below was checked by script as a substring of its cited spec line (no row failed). Rows whose line lies inside a parsed span (49, 50, 51, 54) were dropped by the span rule and are listed after the table.

| ID | Verbatim quote | Citation | Deterministic result |
|---|---|---|---|
| INF-001 | bound the attempts_exhausted tombstone and claimed entries of the issue-watch dispatch store with a durable completion record | source.md:1 | none (best Task 3, 0.583) |
| INF-002 | so an old entry can be dropped while a second launch is still refused and the coordinator can still find claimed work across restarts | source.md:1 | none (best Task 12, 0.538) |
| INF-003 | build on the launch-free trim of PR 1611 | source.md:1 | none (best Task 11, 0.500) |
| INF-004 | the rule for when a claimed entry or tombstone is finished is also an open owner decision (`docs/designs/issue-watcher.md:906`). | source.md:15 | containment -> Task 11 (0.867) |
| INF-005 | Decide what proves a claimed record or tombstone is finished. | source.md:20 | containment -> Task 3 (0.714) |
| INF-006 | Decide where the completion record lives (inside `dispatch.json` with a schema change, or a separate file); inside is simpler to read but forces a migration of every reader. | source.md:20 | none (best Task 1, 0.389) |
| INF-007 | Decide whether a tombstone may be dropped at all, because dropping one lets the watcher try that issue again three more times (the owner decision named in `docs/designs/issue-watcher.md:906`). | source.md:20 | none (best Task 11, 0.458) |
| INF-008 | A wrong removal can start an issue twice, hide unfinished work from the coordinator, or lower the daily launch count so more launches run. | source.md:21 | none (best Task 6, 0.312) |
| INF-009 | Do not drop a protected record just to hit a byte target. | source.md:21 | none (best Task 3, 0.500) |
| INF-010 | The daily launch count must stay equal, re-arm and unknown-outcome replay must still work, and a dry run must still write nothing. | source.md:25 | none (best Task 6, 0.375) |
| INF-011 | its body carries two leaked sibling items (the state-folder filesystem allow-list and the runbook rewrite), which are not part of this work. | source.md:27 | containment -> Task 12 (0.684) |
| INF-012 | it cites an in-flight cap that does not exist in the code | source.md:27 | none (best Task 3, 0.500) |
| INF-013 | Rough split: 3 hours to settle the finished-evidence rule and record location, 5 hours for the record and migration, 3 hours for the cycle, 2 hours for the coordinator reader, 6 hours for tests, 1 hour for docs and 2 hours for review and verification. | source.md:27 | none (best Task 11, 0.391) |
| INF-014 | A new reason needs a row. | source.md:35 | containment -> Task 11 (1.000) |
| INF-015 | Must keep finding unfinished work; a change is likely if the record moves. | source.md:36 | none (best Task 1, 0.375) |
| INF-016 | Existing `__w13` trim tests (19) to extend with tombstone, claimed and completion-record cases. | source.md:37 | none (best Task 6, 0.455) |
| INF-017 | Coordinator claim-listing regression surface. | source.md:38 | containment -> Task 10 (0.600) |
| INF-018 | update with the completion record. | source.md:39 | containment -> Task 1 (0.667) |
| INF-019 | Never use as test fixtures. | source.md:40 | none (best Task 10, 0.500) |

Dropped by the span rule (parsed wins; not counted). These carry the real acceptance text of REQ-821001 and are covered by hand in the card:

| Spec line | Parsed owner | Candidate (abridged) |
|---|---|---|
| 49 | REQ-821001 span | bound finished tombstone entries in `dispatch.json` once the store passes 1 MiB |
| 49 | REQ-821001 span | a store seeded above 1 MiB with finished entries is trimmed without losing any entry that blocks a second launch |
| 49 | REQ-821001 span | Watch out: the plan counts store entries for the in-flight cap ... so pruning must not drop an entry that still counts |
| 50 | REQ-821002 span | `check-config` flags a `state_dir` on a network or non-persistent mount |
| 51 | REQ-821003 span | a merged PR changes the runbook text and the S17 record names the PR |
| 54 | REQ-821002 / REQ-821003 span | W14 and W15 are leaked sibling items and are not part of this work |

## 3. Matching

Stopword set (fixed): `a an the and or but nor so yet if then than as while when of in on at to for from by with without into onto over under about per via within upon is are was were be been being am do does did has have had having will would shall should can could may might must`. Tokens are `[a-z0-9_]+` after case-folding. Task items are the 12 `## Task N:` sections (heading, body and acceptance criteria); the `## Phase` headings are not items. Threshold 0.6 of the quote's distinct content words inside ONE task item; best ratio wins; ties to the first task. The ratios were computed by a read-only script run on standard input (nothing was written).

### 3.1 Parsed rows (exact ID token against the whole tasklist)

| requirement_id | source | match_method | tasklist lines | matched tasks | manual disposition |
|---|---|---|---|---|---|
| REQ-821001 | parsed | exact | 31, 47, 66, 83, 98, 112, 129, 147, 160, 172, 187 | Task 1 to Task 11 | Real coverage: the bound is built in Tasks 1 to 4, 6 and 7, proved in 8 to 10, written up in 11. See the card for what it does not cover (coordinator evidence, eviction clock). |
| REQ-821002 | parsed | exact | 202 | Task 12 | Matched by token only. Task 12 writes a PR-body sentence saying it is NOT delivered; the plan (Constraints line 19) puts it out of scope, as does the issue summary (source.md:54). Not built, by design. |
| REQ-821003 | parsed | exact | 202 | Task 12 | Same as REQ-821002. |

### 3.2 Inferred rows (containment rule)

| ID | method | matched task | best ratio | manual disposition (added by the reviewer; does not change the deterministic result) |
|---|---|---|---|---|
| INF-001 | none | - | 0.583 (Task 3) | Covered: the Goal line and Tasks 1 to 4 and 6 build it. Missed on words only. |
| INF-002 | none | - | 0.538 (Task 12) | PARTLY covered. "a second launch is still refused" is covered (Constraints line 21, Tasks 7 and 8). "the coordinator can still find claimed work across restarts" is NOT kept for a compacted `claimed` entry: Constraints line 22 and Task 10 accept that loss. See card finding F-05. |
| INF-003 | none | - | 0.500 (Task 11) | Covered: Task 6 keeps `trim_store` and calls `compact_store` after it (plan line 114). |
| INF-004 | containment | Task 11 | 0.867 | Right home: Constraints line 20 makes the decision as defaults; Task 11 writes the FU-11 row. |
| INF-005 | containment | Task 3 | 0.714 | Right home: Constraints line 20 states the rule; Task 3 implements `compact_eligible`. |
| INF-006 | none | - | 0.389 (Task 1) | Covered: the record lives inside `dispatch.json` as schema 4 (Task 1). Not named as an owner-reviewable default in Constraints line 20 or Task 12 (only the three age rules are). Low. |
| INF-007 | none | - | 0.458 (Task 11) | Covered: a tombstone is compacted, not dropped, and a row is dropped after 365 days (Tasks 3 and 4); the three-more-attempts consequence is in Task 4 and Task 12. |
| INF-008 | none | - | 0.312 (Task 6) | Covered by Constraints line 21 (invariants), Tasks 3, 7 and 8, and Constraints line 22 (hidden coordinator work, accepted and documented). |
| INF-009 | none | - | 0.500 (Task 3) | PARTLY covered. Protected states are never compacted (Task 3 AC 2). Eviction (Task 4) does drop launch-blocking rows while the store is over the limit; it is gated by the 365 days, so it is not "just to hit a byte target", but the clock is the weak point (card finding F-04). |
| INF-010 | none | - | 0.375 (Task 6) | Covered by Constraints line 21 and Tasks 3, 6, 7 and 8 (day cap, re-arm, replay, dry run each have a named test). |
| INF-011 | containment | Task 12 | 0.684 | Right home. |
| INF-012 | none | - | 0.500 (Task 3) | Covered: Constraints line 19 lists "an in-flight cap" as out of scope. No sentence tells the owner that no such cap exists today (card finding F-13). |
| INF-013 | none | - | 0.391 (Task 11) | An effort estimate, not a requirement. Note: "2 hours for the coordinator reader" assumed a reader change; the plan changes no reader code (Constraints line 19), tests only (Task 10). |
| INF-014 | containment | Task 11 | 1.000 | Accidental match. The plan adds NO new reason (Task 5: `REASON_TABLE` keeps its 80 names), so the requirement is met by not adding one. |
| INF-015 | none | - | 0.375 (Task 1) | PARTLY covered. Task 10 pins the listing around compaction, but a compacted claimed entry leaves the list by design (card finding F-05). |
| INF-016 | none | - | 0.455 (Task 6) | Covered by the new `__w13s2` tests of Tasks 3, 6 and 8. But Task 6's "PR 1611 tests unchanged" cannot hold (card finding F-01). |
| INF-017 | containment | Task 10 | 0.600 | Right home. |
| INF-018 | containment | Task 1 | 0.667 | Wrong task by words: the real home is Task 11 (the documents). Covered. |
| INF-019 | none | - | 0.500 (Task 10) | Covered: Constraints line 23 ("Nothing reads, trims or writes the live store"). |

## 4. Reading of the unmapped rows by hand

Of the 13 rows the matcher left unmapped, by hand:

- 10 are covered by a task, an acceptance criterion or a Constraint line (INF-001, 003, 006, 007, 008, 010, 012, 013, 016, 019). INF-013 is an estimate.
- 3 are only partly covered: INF-002 and INF-015 (the coordinator can still find claimed work, for a compacted claimed entry) and INF-009 (eviction removes launch-blocking rows). None is wholly absent from the plan.
- Manual density: 3 / 22 = 0.1364. The deterministic 0.5909 is left as computed; most misses are one-line restatements whose words sit across several tasks.

Of the 6 inferred rows the matcher mapped: 4 are right (INF-004, 005, 011, 017); INF-014 is accidental (no new reason is added) and INF-018 names Task 1 although its home is Task 11.

Parsed `REQ-821002` and `REQ-821003`: the 100 % parsed coverage hides that 2 of the 3 issue criteria are deliberately not built. The plan says so in Constraints line 19, Task 12 and its AC; the matrix header repeats it.
