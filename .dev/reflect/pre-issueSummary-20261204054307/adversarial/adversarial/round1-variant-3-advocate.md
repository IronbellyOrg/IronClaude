### Variant 3 Advocate (opus alias, refactorer) — Round 1

## Position summary

Variant 3 (refactorer) was the only card to find three defects that would break the plan's own checks or stated behaviour. First, Task 9's rewrite breaks a rule phrase that a test pins (C-006/X-001). Second, Task 5 can leave the "worktree removed: contract gone" source row beside an accepted copy, which forces that row to "could not determine" (C-007/X-004). Third, two dependency-graph gaps (C-005, C-012). It also matches Variant 1 on the `_contract_for` fallback defect (C-002). It is weaker than Variant 1 on how Task 6's slack evidence fails (C-001/X-002). It is weaker than Variant 2 on the parser check (C-003) and the start-time skip (X-003).

## Steelman

**Variant 1 (analyzer):** Its strongest point is C-001. The rule in Task 6 measures the wrong gap. The fixtures hold a worker-report time 1 ms before `dispatch.completedAt` (captured-task-list.json:38 shows 19:39:59.732Z; captured-worker-show-3.json:27 shows 19:39:59.733Z). An executor that finds that "worker_done" time would set a near-zero slack that says nothing about when the coordinator admits. The real keep happens after admit, so every real copy would then be refused. Variant 1 also uniquely catches the guard-refused branch at classify.py:361-365. Its fix for C-002, also checking `kept_dispatch` inside `_rule_finished`, goes further than mine.

**Variant 2 (qa):** Its strongest point is C-003. `_yaml_top` returns `{}` for invalid YAML (probes.py:832-836), and `scalar` turns that into a `worker_status` of None (probes.py:844-853). The plan's "parses as a mapping through `_contract_from_text`" therefore enforces nothing. The issue's own test plan names "malformed copy" and "admitted-status mismatch" tests (issue-body.md:131), and Task 5's test list (plan:92) has neither. On X-003, Variant 2 is also right that the spec requires the window check whenever `dispatch_ended` is present (issue-body.md:46), yet the plan skips the whole check when only the start time is missing (plan:104).

## Verified points

| Point | What I Read | Winner | Grade |
|---|---|---|---|
| C-001 | plan:104; captured-task-list.json:38; captured-worker-show-3.json:14,27; show-1..5:196 (`releaseRequestedAt` only) | V1 | Blocking (Decision) |
| C-002 | classify.py:685-690 (`under` takes every contract under the worktree); issue-body.md:15,54 | V1 = V3 | Blocking (Decision) |
| C-003 | probes.py:832-853; plan:90,92; issue-body.md:45,131 | V2 | Blocking (Decision) |
| C-004 | probes.py:490-491 (`parse_time` returns None for a non-string); plan:46 | V1 = V3 | Medium |
| C-005 | plan:102-110, 128-132 (Task 8 needs the skip text that only Task 6 writes) | V3 | Blocking (Decision) |
| C-006 | test_worker_contract.py:494, 1252-1254; WORKER-CONTRACT.md:292; plan:145,151 | V3 | Blocking (Decision) |
| C-007 | probes.py:2030-2031, 2047-2051; classify.py:930-934, 1071-1072; plan:88,95; issue-body.md:64 | V3 | Blocking (Decision) |
| C-008 | commands.py:9,118 (reports go to `.dev/sweeps/` by design); plan:20,132-136; issue-body.md:69 | none (V2 over-grades it) | Note |
| C-009 | classify.py:361-365; plan:118,124 | V1 | Medium |
| C-010 | WORKER-CONTRACT.md:292 ("a discarded experiment is removed without merging"); plan:145 | V3 | Medium |
| C-011 | WORKER-CONTRACT.md:93,367 already say "bound to"; test_worker_contract.py:1253-1254 (plain substring check) | V3 | Medium |
| C-012 | plan:69, 158 (no task depends on Task 4) | V3 | Medium |
| C-013 | source.md:7 (route to `/sc:design`); issue-body.md:119 (route to `/sc:workflow`) | V2 | Note |
| C-014 | report.py:179-180 (wait age uses `contract.mtime`); plan:90 | V1 | Note |
| C-015 | .gitignore:83-85; plan:73 | V1 = V3 | Note |
| X-001 | test_worker_contract.py:488-496 pins "the coordinator merges the child branch into the feature branch, then removes the child" | V3 | Blocking (Decision) |
| X-002 | show-1..5 fixtures have no admit time; task-list has a worker-report time about 1 ms from `completedAt` | V1 (the evidence rule is wrong either way) | Blocking (Decision) |
| X-003 | issue-body.md:46; plan:104; probes.py:576-577 | V2 | Blocking (Decision) |
| X-004 | same as C-007 | V3 | Blocking (Decision) |

## Strengths claimed

- **C-006/X-001 decides whether Task 9 can pass.** The phrase is pinned at test_worker_contract.py:494. Task 9 requires the order merge, then `--check`, then remove (plan:145), and its acceptance step runs that test (plan:151). Variant 1's line "no existing test pins lines 292-293" is wrong on the file. Under the broken-plan rule this is Blocking (Decision). My card's label "Missing" was the wrong label; the finding stands.
- **C-007 is a defect no other card found.** Today the gone row is appended inside the candidate loop (probes.py:2047-2051). `_source_flags` turns any such `unscanned` row into the could-not-determine note, and `classify_all` then forces the row (classify.py:1071-1072). Task 5's acceptance check (plan:95) never says the gone row must be absent when a copy is accepted. An implementation can therefore pass Task 5 while acceptance item 1 of the issue (issue-body.md:64) fails.
- **C-002 hits the one row that works today.** The only contract that survived on the measured Run belonged to the Coordinator checkout (issue-body.md:15). That checkout is exactly the worktree whose `under` list would collect every kept copy (classify.py:689).
- **The dependency gaps and the rule-text gaps (C-005, C-010, C-011, C-012) appear only in my card.**

## Weaknesses identified in other variants

- **Variant 1** says Task 9 is safe (contradicted by test_worker_contract.py:494). It misses C-007 entirely. It calls the window's upper bound "a plan invention", but the window comes from the spec (issue-body.md:46), and the source itself raises the slack question (issue-body.md:56).
- **Variant 2** grades C-008 as Blocking. The sweep's report folder has been a designed exception from the start (commands.py:9, 118), so the problem is wording only. It lists Task 7 and Task 9 as sound and misses C-002, C-006 and C-007. It labels every finding "Drift" on a plan that contains no code yet.

## Concessions

- **C-001/X-002:** my F1 predicted the blocked branch from one fixture and marked that [INFERRED]. Variant 1 found the real defect: the evidence rule measures the worker-done gap, not the admit delay. My Task 8 dependency fix still matters, but I missed the root cause.
- **C-003:** my F6 framed this as writer/reader drift and graded it Medium. Variant 2 shows the reader check enforces nothing and that two tests from the source are missing. Variant 2 is right, at Blocking.
- **X-003:** I graded the start-time skip a Note about the label text. The plan also skips the whole check while `dispatch_ended` is present, which the spec forbids. Variant 2 is right.
- **C-009 and C-014:** I missed both.

## Shared assumptions

- **A-001: QUALIFY.** It holds only if `/sc:implement` stops the run at a blocked task. If it schedules from `Depends on:` lines, the C-005 and C-012 gaps bite.
- **A-002: QUALIFY.** The sweep writes its own report under `.dev/sweeps/` by design (commands.py:9), so "writes no file" means no file other than that report. The plan should say so in its constraint wording.
- **A-003: ACCEPT.** I re-read the plan, and every plan line I cite (88-110, 118-124, 132-136, 145-160) holds the text the cards quote.

Not checked: the full test_worker_contract.py beyond the matched lines, the JSON rendering in report.py, and whether `dispatchedAt` is ever empty in live Orca data (bears only on how often X-003 happens).
