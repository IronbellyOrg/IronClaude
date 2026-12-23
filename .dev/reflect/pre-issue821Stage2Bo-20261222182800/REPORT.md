# REPORT: UC-1 pre-execution review of the stage 2 plan for issue 821 (durable completion record)

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 132
citations_revalidated: 132
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
review_verdict: FAIL
finding_counts: {blocking: 3, label_high: 0, medium: 10, note: 6}
```

> Citation count note: 113 `path:line` citations of the merged findings were re-read by the evidence validator agent (110 held, 3 weak and kept, 0 dropped); the 19 Pass 2 inferred rows were each checked against `source.md` (0 dropped). All 132 were re-read, which is stricter than the sampling the policy allows above 20 citations, so the policy is `full_reread`. `confidence_calibrated` 0.80 is the mean of the two reviewer calibrations (0.84 and 0.76); the Tier 1 card was calibrated 0.91.

## In plain words

Background: this reviews the 12-task plan for stage 2 of issue 821 (a durable completion record that lets the issue watcher shrink its dispatch store for finished tombstones and claimed entries) against its spec, before anyone builds it. Two independent reviewers and a fault-finder checked it. They agree the plan is well grounded but has three blocking problems and ten smaller ones.
What each answer does: No answer needed. The plan goes back through the workflow's repair step; with 3 blocking and 10 Medium findings at a first review the routing rule regenerates the plan once, with the findings as new input.
Risks: the plan as written drops the row that refuses a second launch (Task 4), hides compacted claimed work from the coordinator's file scan, and carries an acceptance line ("PR 1611 tests unchanged") that cannot pass. If it were implemented as it stands, the watcher could start a second session for an old issue and a coordinator could miss finished work.

## Summary

- Verdict: FAIL. Three Blocking findings (B-1 to B-3), ten Medium (M-1 to M-10), six Note (N-1 to N-6), no label-HIGH finding. `finding_counts` is computed from the merged findings after the evidence validator.
- Route: Tier 2. Rule 4 fired (`S_domains` 3: code, tests, docs); rule 5 also fires (deterministic `S_dev_density` 0.5909, union; 0.1364 after a hand read of the unmapped rows); the parse-density guard (19 inferred rows against 3 parsed) is a table-wide pre-filter that forbids a Tier 1 stop. The Tier 1 card's calibrated confidence was 0.91 (the calibrator accepted it), so rule 6 did not fire.
- Reviewers: reviewer 1 (haiku class, analyzer lens, calibrated 0.84) and reviewer 2 (opus class, qa lens, calibrated 0.76). The executor class (sonnet, taken from the session identity) was removed from the pool, leaving two reviewers; the calibrators were sonnet class (disjoint from the reviewers). `t2_model_class_diversity: degraded`, `t2_vendor_diversity: single`, `calibrator_diversity: full`.
- Engine: `--t2-engine panel` was requested (the default) and fell back to the legacy rotation (rule D4): the three model aliases resolve to `claude-gw-tier1a`, `claude-gw-tier1b` and `claude-gw-tier2`, so the panel template's pinned model ids cannot be launched or checked.
- Adversarial merge: `sc-adversarial-protocol` Mode A, standard depth. Convergence 0.8889 (16 of 18 points agreed after Round 1 and Round 2). Base variant: reviewer 2, chosen by tiebreaker level 1 (debate performance, 9 points against 7) after combined scores 0.8467 (reviewer 1) and 0.8300. The invariant probe returned 15 rows; its two HIGH open items (INV-003, INV-004) blocked convergence and were resolved by regrading the coordinator-listing finding to Blocking (B-2) and eviction to Blocking (B-3) after re-reading `source.md:21` and `discover.py:402-403`; its two Medium open items became M-9 and M-10.
- Input integrity: `input_tree_sha256` 2f60d7b236f5e9228384d192e903f8a0ab498af55ff2b5225b5a804436b2719a over 19 files; re-computed after the merge, no drift.

Findings in full, with every citation and quote, are in `.dev/reflect/pre-issue821Stage2Bo-20261222182800/adversarial/merged-output.md`; the compact list below keeps each finding's grade, claim and fix.

## Findings

### Finding B-1 (Blocking, Decision): Task 6's "PR 1611 tests unchanged" cannot hold

- **Location:** .dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:123 (also :114, :116, :20)
- **Evidence:** the existing test seeds a tombstone with the file 1 byte over the limit and a complete empty read (tests/issue_watch/test_cycle.py:10656-10669: "assert saved > record.STORE_SIZE_LIMIT", "entries == before"); the new compaction turns the tombstone into a row, so both checks fail.
- **Why Blocking:** the acceptance line cannot be met, so the implementer must edit a test the plan says not to touch, weaken compaction, or stop (a named acceptance check changes).
- **Default remediation:** state that this test is rewritten (protected entries only, no tombstone) and the tombstone case moves to the new `__w13s2` test; every other PR 1611 test stays unchanged. Raised by both reviewers and the Tier 1 card (F-01).

### Finding B-2 (Blocking, Missing): a compacted claimed entry leaves the coordinator's list and file scan

- **Location:** .dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:19, :22, :174-178; spec .dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md:25 and :36
- **Evidence:** "the coordinator can still find claimed work" (source.md:25); "Must keep finding unfinished work" (source.md:36); the file scan is fed by the issues of `claimed` entries (src/superclaude/cli/issue_pipeline/discover.py:402-403) and the list is built from `entries` (discover.py:216-228); `status` counts read `doc.entries` only (src/superclaude/cli/issue_watch/cycle.py:2548-2549).
- **Why Blocking:** a stated requirement is lost and the plan says the reader needs no code change; the plan discloses only the list, not the `result.md` and `stage.md` scan. Both advocates first graded it Medium because the loss is disclosed; the invariant probe showed the file-scan part is undisclosed.
- **Default remediation:** keep claimed entries out of compaction, or make the reader read `completed` rows of kind `claimed` for the listing and the file scan (and say what `status` counts do).

### Finding B-3 (Blocking, Safety): eviction drops the row that refuses a second launch

- **Location:** .dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:68, :85, :15, :204; spec source.md:20, :21, :49
- **Evidence:** "Do not drop a protected record just to hit a byte target" (source.md:21); "without losing any entry that blocks a second launch" (source.md:49); Task 4 drops a row "when ... still above `limit`" (plan line 85); `since=entry.updated_at` (plan line 68) lets a 400-day-old entry be compacted and evicted in one commit.
- **Why Blocking:** following the plan loses the launch guard to reach a byte target (safety boundary), against the issue's own words and the plan's Goal.
- **Default remediation:** remove eviction (Task 4 and the `evicted_rows` key) or ship it disabled; never drop a row. Raised by the invariant probe (INV-004) and by reviewer 1 for the clock (R1-F3).

### Finding M-1 (Medium): about ten schema pins are not named in Task 1

Task 1 lists `test_record.py` `:133`/`:136`, `:482`, `:1823`; `TOP_KEYS`, `:185`, `:424`, `V0_STEPS` `:459` with `:467` and `:566`, the "higher" case `:516`, `:2464`, `:2469`, `:2475` and `:2499` break too. Fix: name them. Source: F-02, INV-013.

### Finding M-2 (Medium): Task 6 comes before Task 7

Compaction is wired in one task before the code that turns a row back (plan lines 110, 127, 131; cycle.py:1348). A stop between them leaves code that can start a second session. Fix: swap the order (Task 7 depends on Task 2 only). Source: F-03, R1-F2.

### Finding M-3 (Medium): Task 2's acceptance line names `mark_retry_closed` on a row-only issue

The verb needs an entry in state `unknown` (src/superclaude/cli/issue_watch/record.py:787); plan line 54. Fix: drop that verb from the row-only check or seed an entry. Source: R1-F5.

### Finding M-4 (Medium): Task 8's claimed tests compact nothing

`_claimed_run` ages the claim 10 minutes (tests/issue_watch/test_cycle.py:6336-6343); compaction needs 30 days (plan line 68). The two stores are equal and the tests cannot fail. Fix: age the claim 40 days and assert the row exists before the cycle. Source: F-06.

### Finding M-5 (Medium): Task 12 cites gate logs no task produces

Plan lines 25, 194, 204, 207-210. Fix: add the gate runs, saved under `./artifacts/gates/`, to Task 11. Source: F-07.

### Finding M-6 (Medium): Task 10's "report row" holds only without a kept prompt line

discover.py:121-183; cycle.py:1906. Fix: state both cases and test both. Source: F-08.

### Finding M-7 (Medium): Task 3's threshold test cannot tell `>` from `>=`

`sized_store` holds nothing compactable (tests/issue_watch/test_record.py:3067-3104); plan line 70. Fix: a builder with one compactable tombstone. Source: F-14.

### Finding M-8 (Medium): the record's location is an owner decision made without being named

source.md:20 gives it to the owner; plan lines 20, 33, 204 name only three age defaults. Fix: list "schema 4 inside `dispatch.json`" as a fourth reviewable default. Source: F-15.

### Finding M-9 (Medium): compaction loses the approval event id

`Completed` keeps `kind`, `since`, `floor` only (plan lines 33, 49); the worker contract reads the id from the entry (src/superclaude/core/WORKER-CONTRACT.md:478). Fix: name the loss in Constraints line 22 and Task 12. Source: INV-002.

### Finding M-10 (Medium): Task 1's acceptance run includes a test that fails in an uncommitted tree

`tests/issue_pipeline/test_approval_record.py:299-315` fails while `record.py` is edited and uncommitted; plan lines 25 and 41. Fix: extend the scratch-copy remedy to Task 1's run. Source: INV-012.

### Notes N-1 to N-6 (Note)

N-1 Task 12 tags `Covers: REQ-821002, REQ-821003` although they are not built; N-2 three "Start state:" bullets state no check; N-3 stale design lines `issue-watcher.md:125`, `:487` while Task 11 says no other line changes; N-4 Task 3's size test "prints" numbers pytest captures and Task 11 does not depend on Task 3; N-5 the in-flight-cap watch-out is answered only by "out of scope"; N-6 `tests/issue_watch/test_dispatch.py` is missing from Task 1's pytest list.

### Dropped findings (not defects)

None dropped. Regraded in debate: the Task 6/7 order and the eviction clock (Blocking (Safety) in reviewer 1, conceded to Medium by its advocate; the eviction part returned as B-3 through the probe); reviewer 2's D-14 coverage gap (the label is not in the design document; merged into N-3 as a Note).

## Coverage

Full table: `.dev/reflect/pre-issue821Stage2Bo-20261222182800/artifacts/coverage-matrix.md`.

- Parsed IDs: 3 (REQ-821001, REQ-821002, REQ-821003); all matched by token, `coverage_pct` 1.0000. Only REQ-821001 is built (Tasks 1 to 11); the other two are tagged on Task 12, which says they are not delivered (N-1).
- Inferred rows: 19; 6 matched by the containment rule; `coverage_pct_union` 0.4091; deterministic `S_dev_density` 0.5909 (13 unmapped of 22). On a hand reading of the 13 unmapped rows, 10 are covered by a task, a criterion or a Constraint line and 3 only partly (INF-002 and INF-015: the coordinator can still find claimed work, now B-2; INF-009: "do not drop a protected record just to hit a byte target", now B-3).
- `S_scope` 12 tasks; `S_domains` 3 (code, tests, docs).

## Inferred requirements (Pass 2)

| ID | Verbatim quote | Citation | Match result |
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

No inferred row was dropped by the evidence check (19 of 19 quotes sit in their cited lines of source.md).

## Weak citations kept

Three citations were kept as weak by the evidence validator: B-2 `src/superclaude/cli/issue_watch/github.py:1392-1435` (shows that a read can be empty, not why issues leave discovery), M-2 `src/superclaude/cli/issue_watch/record.py:649-686` (`mark_pending` accepts a missing entry, the row read is in `cycle.py`), M-4 `tests/issue_watch/test_cycle.py:10733-10734` (the tombstone pair's limit of 0, not the claim's age). Each finding stands on its other citations.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 132` = 0.00

## Recommendations

### Recommendation R-1: Settle the three blocking design points before any repair

- **File:** .dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md
- **Change:** drop eviction (B-3), keep claimed work visible to the coordinator (B-2: either do not compact claimed entries or read claimed rows in `discover.py`), and rewrite the old `__w13` test instead of keeping it unchanged (B-1).
- **Verifier:** the new plan has no task that removes a row; Task 10 covers the listing and the file scan of a compacted claim; `uv run pytest tests/issue_watch/test_cycle.py -q -k w13` passes in the plan's acceptance lines.
- **Linked deviation(s):** B-1, B-2, B-3
- **Priority:** P0

### Recommendation R-2: Reorder and correct the test tasks

- **File:** the same plan file
- **Change:** put the rehydrate task before the commit-point task (M-2), name every schema pin (M-1), age the claimed-test fixtures 40 days (M-4), use a compactable builder in the threshold test (M-7), fix Task 2's row-only criterion (M-3) and Task 10's report-row claim (M-6).
- **Verifier:** each task's acceptance lines name a check that fails when the code is wrong.
- **Linked deviation(s):** M-1, M-2, M-3, M-4, M-6, M-7
- **Priority:** P1

### Recommendation R-3: Carry the gates and the owner-reviewable decisions in the plan text

- **File:** the same plan file (Constraints, Task 1, Task 11, Task 12)
- **Change:** add the gate runs with saved logs and the scratch-copy run (M-5, M-10), list the record location as a reviewable default (M-8), and name the lost approval event id (M-9).
- **Verifier:** the PR body draft cites existing log file names and lists four reviewable defaults.
- **Linked deviation(s):** M-5, M-8, M-9, M-10
- **Priority:** P1

### Recommendation R-4: Apply the six notes as small edits

- **File:** the same plan file
- **Change:** N-1 to N-6 as listed above.
- **Verifier:** the plan gate passes and no `Covers:` line names REQ-821002 or REQ-821003.
- **Linked deviation(s):** N-1 to N-6
- **Priority:** P2

## Follow-up candidates

The ten Medium findings (M-1 to M-10) are the follow-up candidates; this run had no person present, so it only records them. Inside `/sc:workflow` they are repaired by the remediation step.

## Findings block

The block restates the findings above and adds none (severity CRITICAL is a Blocking finding; MAJOR with `blocking` false are the ten Medium findings; MINOR are the six Notes).

```findings-v1
{"id": "B-1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "with the pull request 1611 tests unchanged", "refs": [], "claim": "Task 6's acceptance line cannot hold: the existing protected-only over-the-limit test seeds a tombstone that the new compaction removes, so its two assertions fail."}
{"id": "B-2", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "Known lost evidence, to be documented and tested, not hidden", "refs": ["REQ-821001"], "claim": "A compacted claimed entry leaves the coordinator's pending list and its result and stage file scan, against the requirement that the coordinator can still find claimed work; the plan discloses only the list and says the reader needs no change."}
{"id": "B-3", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "dropping such rows after a year", "refs": ["REQ-821001"], "claim": "Eviction removes the row that refuses a second launch only to reach the byte limit, against the issue's own words; the year is also counted from the old entry's last change."}
{"id": "M-1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "update the pins of the old version", "refs": [], "claim": "Task 1 names three schema pins; about ten more tests break on the bump to schema 4."}
{"id": "M-2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "Depends on: Task 2, Task 6", "refs": [], "claim": "Compaction is wired in (Task 6) before the code that turns a row back into an entry (Task 7), leaving a task boundary where a second launch is possible."}
{"id": "M-3", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "mark_retry_closed", "refs": [], "claim": "Task 2's acceptance line names mark_retry_closed on a row-only issue, which the code refuses."}
{"id": "M-4", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "claim": "Task 8's claimed tests age the claim 10 minutes, so compaction changes nothing and the tests cannot fail."}
{"id": "M-5", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "claim": "Task 12 cites gate logs and a scratch-copy run that no task produces."}
{"id": "M-6", "severity": "MAJOR", "blocking": false, "category": "contradiction", "claim": "Task 10 says a turned-back claim is a report row, which holds only when no kept prompt line exists."}
{"id": "M-7", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "claim": "Task 3's byte-exact threshold test reuses a builder with nothing compactable, so it cannot tell > from >=."}
{"id": "M-8", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "claim": "Where the completion record lives is an owner decision that Task 1 makes without naming it among the reviewable defaults."}
{"id": "M-9", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "claim": "Compaction loses the approval event id that the closing step reads from the entry; the plan does not name this loss."}
{"id": "M-10", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "claim": "Task 1's acceptance run includes a test that fails in any tree where record.py is edited and uncommitted."}
{"id": "N-1", "severity": "MINOR", "blocking": false, "category": "other", "claim": "Task 12 tags REQ-821002 and REQ-821003 as covered although they are not built."}
{"id": "N-2", "severity": "MINOR", "blocking": false, "category": "other", "claim": "Three Start state bullets state no check."}
{"id": "N-3", "severity": "MINOR", "blocking": false, "category": "other", "claim": "Design lines issue-watcher.md:125 and :487 stay stale while Task 11 says no other line changes."}
{"id": "N-4", "severity": "MINOR", "blocking": false, "category": "other", "claim": "Task 3's size test prints numbers that pytest captures and Task 11 does not depend on Task 3."}
{"id": "N-5", "severity": "MINOR", "blocking": false, "category": "other", "claim": "The in-flight-cap watch-out is answered only by out of scope."}
{"id": "N-6", "severity": "MINOR", "blocking": false, "category": "other", "claim": "test_dispatch.py is missing from Task 1's pytest list."}
```
