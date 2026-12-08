# Tier 1 card (UC-1, pre): plan TASK-WF-issueSummary-20261203-223214 vs its source

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/source.md
Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/TASK-WF-issueSummary-20261203-223214.md
Codegraph: index_state=stale, checked_at=2026-12-03T22:37:01Z (an init was still running); degraded: graph:stale. Floor (Grep/Read) used.
Executor class: unknown source; session model claude-gw-tier1b (the sonnet alias) is excluded from reviewers.

## Requirement extraction (Step 1B.0)

Pass 1 (ID regex): 0 parsed IDs. The source is a free-form issue summary with no R-/REQ-/SPEC-/T- labels.
Pass 2 (inference): 11 quote-pinned rows. inferred_count (11) > parsed_count (0), so coverage_degraded = parsed-sparse and the Tier-1 stop is forbidden (SKILL.md Step 1B.2b). Matching below was done by hand against task text (containment judgement), not by a script.

## Coverage matrix (source: inferred)

| Row | Quote (source.md line) | Matched task(s) | Method |
|---|---|---|---|
| INF-001 | "Add one table of allowed Orca commands to the coordinator skill" (L12) | Task 1 | containment |
| INF-002 | "extend the existing skill-text tests so commands anywhere in that skill folder must be listed and must not violate a short deny list" (L12) | Task 2, Task 3 | containment |
| INF-003 | "The owner selected the smaller option C: no per-step lists and no new `refuse(argv)` function." (L12) | none (Constraints section only) | none |
| INF-004 | "The deny list covers worker-stop, terminal send to a worker, run-create without the owner's line, and task-create or worker-start from a worker" (L12) | Task 3, Task 5 | containment |
| INF-005 | "it must not reject legitimate coordinator-side worker-start" (L12) | Task 3, Task 5 | containment |
| INF-006 | "Real `orca skills get orchestration` invocation inside a timeout wrapper; a Markdown-only scan would miss it." (L22) | Task 2, Task 4 | containment |
| INF-007 | "Reuse `_files`, `_section` and the `check_codes` text-reading pattern; extend positive and negative-copy tests rather than create a second scanner." (L24) | Task 2, Task 4, Task 5 | containment |
| INF-008 | "Actor/owner-context recognition and whether to recognize `orca-ide` still need explicit design choices" (L33) | Task 1, Task 3, Task 4 | containment |
| INF-009 | "This is a static policy check, not a runtime security boundary or authorization-engine change" (L33) | none (Constraints section only) | none |
| INF-010 | "Neighboring regressions for the merged loader and startup policy." (L26) | Task 1, Task 5 | containment |
| INF-011 | "1 hour for extraction/context conventions and table, 3 hours for shared scanning and negative fixtures, 2 hours for regressions and sync checks" (L33) | Task 1, Task 5 (make sync-dev, make verify-sync) | containment |

coverage_pct (parsed) = null. coverage_pct_union = 9/11 = 0.8182. unmapped_requirements_union = INF-003, INF-009. Both are non-goals that the plan honours in its Constraints section; they are not missing work. S_dev_density = 2/11 = 0.18.

## Grounded observations on the plan (Read from live files)

- Existing lowercase `orca ` hits in the skill folder: SKILL.md line 61 (`orca orchestration worker-start`), refs/start-worker.md line 6, refs/watch.md line 6 (`orca orchestration` check and wait, the partial command the plan rewords), scripts/load-guide.sh line 17. The plan's reword of watch.md is therefore needed.
- Dependents the plan names exist and constrain the edit: check_boundaries (tests/commands/test_coordinator_command.py:83), check_ordering (tests/skills/test_coordinator_startup_contract.py:50), check_skill_md 200-line cap (tests/skills/test_coordinator_protocol.py:208).
- WORKER-CONTRACT.md lines 175 and 177 let the coordinator type one copy with `orca terminal send` into an idle worker terminal. The plan's blanket deny of every `terminal send` in the skill folder is stricter than that, and the plan says so in Constraints.

## Candidate defects (T1, unverified by a second reader)

- C1 Note: Task 4 asks for "a thirteenth table row added", but the real table has two rows, so the test must add eleven.
- C2 Note: Task 5 acceptance says `git status --short` lists only four paths plus the plan package, but `.dev/issues/787/` is already untracked and will also appear.
- C3 Medium?: WORKER_ACTOR_RE is described only by example phrases. The wave-2 table row says "Start the worker" before the command and "the worker is running" after it, so a loose regex would reject the legitimate coordinator `worker-start`.

## Verdict (T1)

Plan covers every source requirement that is work (9/11 by task; 2 are constraints). No blocking defect found at Tier 1. Self-reported confidence 0.80. Tier 2 is forced by coverage_degraded = parsed-sparse regardless of confidence.
