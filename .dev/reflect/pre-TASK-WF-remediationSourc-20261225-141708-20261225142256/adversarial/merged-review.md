<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer-1-card, analyzer) -->
<!-- Merge date: 2026-12-25T15:25:00Z -->

# Merged review card

<!-- Source: Base (original, modified) — verdict line replaced per Change #5 (debate X-001) -->
**Verdict: FAIL, 2 blocking findings (M1, M2, both in Task 1 and repaired together), 3 Medium findings (M3 in Task 2, M4 in Task 6, M5 in Task 7) and 1 note (N1).**

## Findings

<!-- Source: Base (original, modified) — repair wording and wider test citation taken from Variant 2 (reviewer-2-card), finding 1, per Change #1 -->
### M1. Blocking (Decision): an acceptance line cannot be met.

- Defect: plan line 44 re-runs the timing list under `orca-ide`, line 50 puts those rows under "must fail today", and line 72 expects exit 0 today.
- Evidence: all four commands start with `git push origin x; ` (`tests/hooks/test_launch_level_guard_worker.py:90-106`), so they are already refused (exit 2).
- Repair: split the swapped rows into rows that newly fail and rows that already pass before and after. The swapped timing rows belong to the second group.

<!-- Source: Base (original, modified) — link to M1 added and repair replaced per Change #2 (debate A-001; invariant probe INV-001, INV-002, INV-005) -->
### M2. Blocking (Decision): the new timing row never times the new code.

- Defect: the guard refuses commands over 65,536 bytes without checking anything else (`src/superclaude/hooks/scripts/launch-level-guard.sh:537-538`).
- Evidence: the row at plan line 68, `orca-ide status ` repeated 5,000 times, is 80,019 bytes. A slow new branch would still pass (spec line 77).
- Evidence: swapped old rows of 108,019 and 69,019 bytes are also skipped. The path form skips all four.
- M1 and M2 are repaired together.
- Repair: every timing row that is meant to time the second name (`orca-ide`) is under 65,536 bytes in the name form it uses.
  - 3,000 repeats of the bare `status` row is 48,019 bytes.
  - The path form of the same row at 3,000 repeats is 120,019 bytes. The largest path-form count that fits is 1,637.
  - The timing rows are hand-sized new rows. They are not taken from the name-swap helper, because a swap cannot change a repeat count.
  - The existing rows under the first name (`orca`) keep their counts.
  - If the timing rows are listed with the "stay refused" rows, the count "four other" in plan line 138 is corrected, or the timing rows keep their own group.

<!-- Source: Variant 2 (reviewer-2-card), finding 2 — merged per Change #3 -->
### M3. Medium: Task 2 does not require path-form coverage for every blocked worktree command.

- Defect: requirements line 104 asks for both the bare and the path form of every refused list entry. Plan lines 82-87 only replace the name in existing rows and add one direct path example.
- Evidence: plan lines 94-95 can pass without exercising the remaining rows with paths. The coverage matrix marks this requirement covered, but Task 1's two-form helper does not cover Task 2's separate worktree tests.
- Grade: Medium. Requirements line 55 controls what Task 2 writes, and the plan matches it. Requirements line 104 is the behaviour. The Task 5 edit delivers it, because the worktree guard compares the name after the path is stripped (`src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:86`, `:141`, `:145`).
<!-- Source: Invariant probe, INV-008 — merged per Change #3 -->
- Repair: Task 2 runs the swappable blocked rows in both the bare and the path form, with distinct keys per form or a stated row count. The list is a dictionary keyed by row name (`tests/hooks/test_require_orca_worktree_agent.py:57`), so a second form under the same keys would replace the first without notice.

<!-- Source: Base (original, modified) — renumbered from F3 to M4; "Fix" label renamed "Repair" -->
### M4. Medium: Task 6 lacks a dependency on Task 5.

- Defect: Task 6 depends only on Task 4 (plan line 162).
- Evidence: its test run (plan line 170) includes worktree guard tests that pass only after Task 5.
- Repair: add Task 5.

<!-- Source: Base (original, modified) — renumbered from F4 to M5; "Fix" label renamed "Repair" -->
### M5. Medium: Task 7 leaves stale lines in the technical reference.

- Defect: Task 7 updates only rows 1696 and 2044 (plan line 184). The requirements name rows 1696 and 2044 only (requirements line 45).
- Evidence: line 84, heading 1494 and row 1698 of the same document (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`) will still say the gap is open.
<!-- Source: Invariant probe, INV-004 — merged per Change #4 -->
- Evidence: lines 2021 and 2033 of the same document go stale as well. Line 2021 says running the printed `orca-ide` commands "would bypass both scripts". Line 2033 says no test "runs the guard or gate under `orca-ide`/`orca-dev`".
- Repair: fix them or record a follow-up.

<!-- Source: Invariant probe, INV-010 — merged per Change #7 -->
### N1. Note (follow-up candidate): a second size limit is not timed under the second name.

- Observation: the send-or-ask check runs only at or under 8,192 bytes (`src/superclaude/hooks/scripts/launch-level-guard.sh:649`).
- Evidence: its own timing test (`tests/hooks/test_launch_level_guard_worker.py:81-87`) is not re-run under the second name (`orca-ide`). The one new timing row is the row at plan line 68.
- The requirements ask for one timing row only (requirements line 77), so this is not a plan defect.
- Repair: none demanded.

<!-- Source: Base (original, modified) — closing sentence added from Variant 2 (reviewer-2-card) per Change #8 -->
## Checked and sound

These points were checked by reading:

- The named script, hook registration and test pin lines are right.
- The launch guard change only adds refusals.
- The worktree guard change loses no refusal I could trace, and `orca worktree create() orca-ide status` stays refused.
- Apart from the timing list, I found no swapped row already refused today.
- The new "version 6 is stale" test fails before the constant moves.

No commands or tests were run. Runtime results remain unverified.

<!-- Source: Base (original, modified) — ids renumbered; grade word added to each claim per Change #6; M2 and M5 claims updated per Changes #2 and #4; M3 from Variant 2 (reviewer-2-card), finding 2, per Change #3; N1 from invariant probe INV-010 per Change #7; refs per Change #8 -->
## Findings block

```findings-v2
{"id":"M1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 1 requires swapped timing-list rows to exit 0 today, but each starts with 'git push origin x; ' and is already refused for a bound worker, so the fail-first acceptance line cannot be met.","refs":["REQ-1853007","REQ-1853008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md","line_start":44,"line_end":50},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md","line_start":72,"line_end":72},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md","line_start":54,"line_end":54}]}
{"id":"M2","severity":"CRITICAL","blocking":true,"category":"other","lens":"reflect-pre","claim":"Blocking (Decision): The new timing row is 80019 bytes, over the guard's 65536 BIG cutoff, so the orca-ide word scan never runs and a slow branch still passes; most swapped timing rows are also over. Repair together with M1: every orca-ide timing row stays under 65536 bytes in the name form it uses (bare status row 3000 repeats; path form at most 1637).","refs":["REQ-1853007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md","line_start":68,"line_end":68},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md","line_start":44,"line_end":44},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md","line_start":77,"line_end":77}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: Task 2 swaps existing worktree rows and adds one path example, but never requires every eligible blocked row in both bare and path forms. Its acceptance checks can pass without the coverage required by source line 104.","refs":["REQ-1853001","REQ-1853007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md","line_start":82,"line_end":87},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md","line_start":93,"line_end":96},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md","line_start":104,"line_end":104}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: Task 6 depends only on Task 4, but its acceptance runs the worktree guard tests, which pass only after Task 5.","refs":["REQ-1853008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md","line_start":162,"line_end":170}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: Updating only rows 1696 and 2044 leaves the technical reference saying orca-ide still passes or is not fixed (lines 84, 1494, 1698); lines 2021 and 2033 go stale as well.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md","line_start":184,"line_end":184},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md","line_start":45,"line_end":45}]}
{"id":"N1","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: The send-or-ask check runs only at or under 8192 bytes and its own timing test is not re-run under orca-ide. The requirements ask for one timing row only, so this is a follow-up candidate, not a plan defect.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md","line_start":68,"line_end":68}]}
```
