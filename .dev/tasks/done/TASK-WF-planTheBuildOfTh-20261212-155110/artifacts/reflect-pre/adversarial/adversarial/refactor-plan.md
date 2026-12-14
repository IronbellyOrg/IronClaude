# Refactoring Plan

## Overview

- Base variant: Variant 2 (`variant-2-original.md`, reviewer 2, qa persona, 13 findings)
- Incorporated variants: Variant 1 (`variant-1-original.md`, reviewer 1, analyzer persona, 7 findings); round 2.5 invariant probe (`invariant-probe.md`)
- Planned changes: 8 (6 edits of base findings or text, 2 new findings)
- Rejected changes: 5 (see below)
- Overall risk: Low (finding text only; no grade is raised or lowered except where the debate agreed)
- Paths used in the JSON lines below: PLAN = `.dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md`, SRC = `.dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/source.md`, DESIGN = `.dev/designs/20261210-post-release-update/design.md`; the lines below carry the real paths already, copy them exactly.

## Planned Changes

### Change #1: F1 merged with variant 1's F3 and F7 (mirror constraint)

- Source: Variant 1 F3 and F7 (debate points C-001 equal, C-008 won by variant 1)
- Target: base F1
- Approach: replace the base F1 line with the line below
- Rationale: both cards agree on the contradiction (C-001). Variant 1 and advocate 2 (conceded) show `.claude/` holds no skill mirror here, so "deletes two stale files" is wrong; the step has nothing to delete (C-008, 70%).
- Risk: Low

```text
{"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Constraint 'Do not edit .claude/' contradicts Task 18, which runs make sync-dev (it writes the .claude mirror) and deletes stale copies there; no skill mirror exists here, so nothing to delete. Name the step as the one exception and add 'if present'.","refs":["INF-001","INF-007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":24,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":256,"line_end":256},{"role":"spec","path":".dev/designs/20261210-post-release-update/design.md","line_start":183,"line_end":183}]}
```

### Change #2: F8 merged with variant 1's F1 and F2 (dependency lines)

- Source: Variant 1 F1 and F2, advocate 1 round 2 (executor works in document order, `~/.claude/skills/sc-implement-protocol/SKILL.md` lines 89 and 97); debate point C-002 (equal, 55%), A-001 (accepted by both)
- Target: base F8
- Approach: replace the base F8 line with the line below
- Rationale: adds that Task 13 also needs Task 12's tests, and the reason it is harmless
- Risk: Low

```text
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Incomplete dependency lines: Task 12 omits Task 7 (T2 needs the additive-diff text); Task 13 lists only Task 11, but T3 reads files from Tasks 6 to 10 and needs Task 12's tests. Harmless: /sc:implement works in document order.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":174,"line_end":174},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":187,"line_end":187}]}
```

### Change #3: F10 reworded (the `git diff` check)

- Source: advocate 1 round 1 and 2 (mechanism), advocate 2 round 2; debate point C-007 (unresolved, edge variant 2, 50%)
- Target: base F10
- Approach: replace the base F10 line with the line below
- Rationale: both advocates agree the check is correct today (HEAD equals the ref, 5d639ea68) and fragile later (the ref is shared by all worktrees of this clone); the base's "only while HEAD sits at the tip" was imprecise
- Risk: Low

```text
{"id":"F10","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 18's 'git diff --name-only origin/integration' is right today (HEAD equals the ref) but the ref is shared by all worktrees and moves on any fetch; a merge-base form is stable. The plan never names or checks branch clayphi/issue-1270 (INF-006).","refs":["INF-006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":261,"line_end":261},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/source.md","line_start":1,"line_end":1}]}
```

### Change #4: F12 merged with variant 1's F6 (red-first checks)

- Source: Variant 1 F6; debate point C-009 (variant 1, 57%, conceded by advocate 2)
- Target: base F12
- Approach: replace the base F12 line with the line below
- Rationale: variant 1's point (one planted string proves one pattern of about 15) is the stronger half; the base's point (the tests read fixed paths) is kept
- Risk: Low

```text
{"id":"F12","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 13 shows T3 can fail with one planted string (`five workstreams`) and names 'a scratch copy', but the tests read fixed repo paths and about 15 patterns exist; a bad escape would never match yet pass. Plant one hit per pattern (revert or add a string, then restore).","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":182,"line_end":182},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":191,"line_end":196}]}
```

### Change #5: F13 relabelled

- Source: advocate 1 round 2 concession and advocate 2 round 2 (both: label too strong); debate point C-013 (variant 2, 55%)
- Target: base F13
- Approach: replace the base F13 line with the line below (category other; the same severity and grade)
- Risk: Low

```text
{"id":"F13","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The source names design sections 9 and 12 as source of truth, but no task cites sections 6, 9 or 12, so INF-001 'covered' is overstated. Coverage gap only: section 9 is 'Cut or deferred' and carries no edit.","refs":["INF-001"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/source.md","line_start":1,"line_end":1},{"role":"spec","path":".dev/designs/20261210-post-release-update/design.md","line_start":301,"line_end":332}]}
```

### Change #6: add two findings from the invariant probe (append after F13)

- Source: `invariant-probe.md` INV-013 (MEDIUM, UNADDRESSED) and INV-005 (LOW, UNADDRESSED)
- Target: end of the base findings block
- Approach: append the two lines below
- Risk: Low

```text
{"id":"F14","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No task runs the seven named test targets before editing, so a test already red at HEAD would be blamed on the edits. Add a baseline run of Task 18's test list as the first step of Task 1.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":30,"line_end":39},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":260,"line_end":260}]}
{"id":"F15","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 17 says the new heading uses 'the heading form of its neighbours (### Breaking:)', but the first subsections under [Unreleased] are not Breaking ones (CHANGELOG.md:7); ### Breaking: sits at lines 79 and 88. 'First subsection' also shifts when sibling pieces land.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md","line_start":245,"line_end":245},{"role":"spec","path":"CHANGELOG.md","line_start":5,"line_end":7}]}
```

### Change #7: Summary section

- Source: Variant 1 Summary; debate outcome
- Target: base `## Summary`
- Approach: replace the section body with the text below
- Risk: Low

```text
The plan covers every design edit row (E1 to E24), test (T1 to T4), the section 3 sweep and the section 4.2 order, and its task text matches the design's replacements apart from small string slips. No finding is blocking (two debating advocates and a fault-finder agreed). The real weaknesses are acceptance checks that cannot fail (Task 14 cannot detect a skipped routing-row edit; Task 18's last text search has no pass condition), a constraint that clashes with Task 18's mirror step, no baseline test run before the edits, and wording or list slips. Incomplete dependency lines are harmless because the executor works in document order. This card merges reviewer 2's card (base) with reviewer 1's card after a two-round debate; both reviewers ran on one model class, so their agreement is not two independent checks.
```

### Change #8: Checks run section

- Source: Variant 1 checks 1 to 5, 11, 14 and 15
- Target: base `## Checks run`
- Approach: keep the base bullets and append the bullets below
- Risk: Low

```text
- Grepped SKILL.md for each string the plan says must disappear: `whose name contains` at line 71, `pre-tag` at lines 73 and 303, `newest first` at line 95, `under the repo's version scheme` at line 76, `release gate` at line 41, `hand-testable` at line 3; each has a named replacement row.
- Checked that every leftover D and E line of SKILL.md (48, 49, 136, 157, 169, 189, 191, 197, 220, 272, 294, 321, 322, 332) is covered by an E8 row, and that the playbook, report template, manifest template, additive-diff and golden-rule hits all fall inside E9 to E15.
- Checked the pinned lines: the WARN line is the only line with `then continue, anchored to the tag` (line 74); the pinned Output and Exit lines are 103 and 105 (Wave 1); the two audit rows in `tests/skills/test_worker_contract.py` quote the Anchor paragraph and the `Never stage machine-generated` line, which no task edits.
- Checked the dependency chain of Task 13 transitively (it reaches Tasks 1 to 5 and 11, not 6, 7, 8, 10 or 12), and that the branch ref equals origin/integration (5d639ea68) and `.claude/` holds no skill mirror.
- Both reviewers had Read, Grep and Glob only and ran no commands; the invariant probe agent ran `rg` and `git diff --stat` and found the design's hit counts reproduce at HEAD.
```

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach stays |
|---|---|---|
| C-003, C-004 | Variant 1's F4 and F5 wording | Same facts, same MINOR; the base wording (F7, F4) already states them |
| S-001 | Variant 1's bundled findings | One fact per finding grades cleanly (variant 2, 58%) |
| A-002 | Variant 1's claim of deeper design checks | Edge is small (52%); both did the same kind of checks; no change to a finding |
| C-007 | Raising F10 to MAJOR | Both advocates agree it is a robustness point, not a defect today |
| Probe INV-002, INV-004 | Adding them as findings | LOW, harmless (the `sync-dev` check passes today; Task 1 does both halves); recorded in the debate transcript only |

## Risk Summary

All changes touch finding text only and keep every citation to a real line (checked by the evidence validator in Wave 5). Rollback for any change: restore the base finding line from `variant-2-original.md`.

## Review Status

Auto-approved (non-interactive run).
