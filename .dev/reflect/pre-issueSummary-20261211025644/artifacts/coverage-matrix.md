# Coverage matrix (UC-1, Tier 1 card)

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261211-025241/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-issueSummary-20261211-025241/TASK-WF-issueSummary-20261211-025241.md`.
input_tree_sha256: 82bdc79f644e83e247f85495e049ad1b81b05c949d83e1584b0eac5a196799bf (7 files)

## Parsed rows (Pass 1, ID regex)

| id | source | requirement (short) | task | result |
|---|---|---|---|---|
| REQ-1081001 | parsed | Augment finding answered: script takes folder from own location, or marked archived and not rerunnable | Task 1 | mapped |
| REQ-1081002 | parsed | A person re-read gaps 13, 14, 16, 17 and 3 corrections; confirmed or fixed with frozen lines kept or held for owner | Tasks 2, 3, 4 | mapped (person confirmation deliberately left to owner, per next-steps.md line 14) |
| REQ-1081003 | parsed | Unregistered numbers and post-pin paths read and registered, or left listed with a reason | Tasks 5, 6, 7, 8 | mapped |

## Inferred rows (Pass 2; quote + citation into source.md)

| id | quote (verbatim) | citation | task | result |
|---|---|---|---|---|
| INF-001 | "Frozen lines (verdicts, states, owners, slots) must not change in the same pull request as a wording fix." | source.md:25 | Constraints, Task 4 and Task 8 acceptance criteria | mapped |
| INF-002 | "Resolve the stale package path finding by marking this one-off script archived and not rerunnable, including its dependency on an uncommitted draft" | source.md:12 | Task 1 | mapped |
| INF-003 | "Independently re-read gaps 13, 14, 16 and 17 against their supporting evidence, record confirmation or fix wording, and hold any proposed frozen-line change for the owner." | source.md:13 | Tasks 2, 4 | mapped |
| INF-004 | "Independently check the three post-review corrections from Tasks 6, 7 and 11 and record confirmation or non-frozen wording corrections." | source.md:14 | Tasks 3, 4 | mapped |
| INF-005 | "Triage the 146 unregistered issue and pull request numbers, distinguish their kinds, and add register entries for evidence read or explicit reasons for retaining unread entries" | source.md:15 | Tasks 5, 6 | mapped |
| INF-006 | "Assess the 40 post-pin cited paths, seven unread pull requests and listed issue closures for effects on the document" | source.md:16 | Tasks 7, 8 | mapped |
| INF-007 | "Check the completed document changes for coverage of every follow-up item and verify that verdicts, states, owners and slots remain unchanged" | source.md:17 | Task 8 acceptance criteria (no separate verify task, by workflow rule) | mapped |

## Counts

- parsed_count 3, inferred_count 7, coverage_pct 1.0 (3/3), coverage_pct_union 1.0 (10/10), unmapped 0.
- Step 1B.2b: inferred_count (7) > parsed_count (3), so `coverage_degraded: parsed-sparse`. The T1 stop is forbidden; route is Tier 2.
- S_scope 8 tasks / about 10 files named, S_domains 3 (docs, scripts, evidence artifacts), S_dev_density 0.0.
