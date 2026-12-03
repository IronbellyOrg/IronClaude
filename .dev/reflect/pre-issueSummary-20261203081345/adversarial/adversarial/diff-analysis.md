# Diff Analysis: reviewer-card Comparison (pre-execution review of the issue 782 plan)

## Metadata
- Generated: 2026-12-03
- Variants compared: 2 (variant 1 = reviewer-1-card.md, claims claude-gw-tier1a / opus class; variant 2 = reviewer-2-card.md, claims claude-gw-tier2 / haiku class, self-reports "OpenAI ChatGPT", identity unverified)
- Total differences found: 20
- Categories: structural (3), content (12), contradictions (3), unique (7), shared assumptions (3)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Section order | persona/model header, Verdict, Findings, Judgement of T1 candidates, Checked, self-report | same order | Low |
| S-002 | Finding count and grading | 5 findings: 1 Blocking (Decision), 3 Medium, 1 Note | 5 findings: 3 Blocking (2 Missing, 1 Decision), 2 Note | Medium |
| S-003 | Identity record | self-report "claude-gw-tier1a (Claude, Anthropic)" matches header | header carries `model_observed` note: self-report "OpenAI ChatGPT", backend not exposed; identity unverified | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | (a) Task 8 test-set edit | R1-1 Blocking (Decision): bare `coordinator` breaks `_OTHER_COMMANDS` (holds `sc:` names, compared with `==`) | silent | High |
| C-002 | (b) Task 7 acceptance sentence at plan line 105 | silent (reads test_worker_contract.py 1922-1931 as "Checked", raises nothing) | R2-3 Blocking (Decision): the removal test passes when the checker raises; the positive membership test is the one that fails | High |
| C-003 | (c) "every writing step names a template" | R1-5 Note: Task 3 criterion "each wave row that names a template is one that writes a file" cannot be tested as worded | R2-2 Blocking (Missing): planned tests check references that exist, not writing steps that omit a template | High |
| C-004 | (d) kill-and-restart test | silent | R2-1 Blocking (Missing): plan line 24 drops S04-F10 kill test without an approved deferral | High |
| C-005 | (e) developer guide never-as-worker copy | R1-3 Medium: guide line 982 copies the list, no task updates it, Constraint forbids it | silent | Medium |
| C-006 | (e) user docs and CHANGELOG (F3) | F3 confirmed Medium: docs/user-guide/commands.md:103-105, but "no test needs the coordinator entry" | F3 rejected: source does not require a docs or changelog entry | Medium |
| C-007 | (f) Constraints vs Task 8 plugin copy (F2) | F2 confirmed Medium: parity test fails if the copy is skipped; Task 8 byte check catches it | F2 changed to Note (R2-4): intent is clear, state the copy as an exception | Low |
| C-008 | (g) wave 7 and `gh pr merge` | R1-2 Medium: plan line 41 pulls SPEC 140-158, which holds `gh pr merge --match-head-commit` at SPEC.md:157, while line 46 forbids it | silent | Medium |
| C-009 | (h) D08 glossary line | R1-4 Medium: D08 item 9 puts the glossary line in HOW-WE-WORK.md and the command; plan keeps it only in the command | silent | Medium |
| C-010 | F1 (fallback issue number "a later child of 716") | confirmed Medium | rejected (fallback is stated at plan:41) | Low |
| C-011 | F4 and R2-5 (garbled sentence at plan line 52) | F4 confirmed Note | R2-5 Note, with a rewrite | Low |
| C-012 | F5 (labels provisional) | rejected | rejected | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Grade of F2 / R2-4 (plugin copy vs Constraint) | Medium | Note | Medium |
| X-002 | F3 user docs and CHANGELOG: is an entry needed | confirmed Medium | rejected, not required | Medium |
| X-003 | F1 fallback issue number: defect or not | confirmed Medium | rejected | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | 1 | R1-1: `_OTHER_COMMANDS` holds `sc:` names; bare `coordinator` fails the Task 8 run | High |
| U-002 | 1 | R1-2: wave 7 command source conflicts with the acceptance rule | Medium |
| U-003 | 1 | R1-3: developer guide never-as-worker copy at line 982 | Medium |
| U-004 | 1 | R1-4: D08 glossary line for HOW-WE-WORK.md | Medium |
| U-005 | 2 | R2-1: S04-F10 kill-and-restart check dropped | Medium |
| U-006 | 2 | R2-2: no test that a writing step names a template | High |
| U-007 | 2 | R2-3: wrong test named for the Task 7 outcome | High |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | An implementer follows plan text literally, so a wrong token in an instruction or acceptance line is a defect (this drives the grading of R1-1 and R2-3) | Both cards grade wording-level mismatches as Blocking or Medium | High | UNSTATED, promoted (L3: guard condition on the acceptance checks) |
| A-002 | The only existing tests the plan touches are the ones the cards read; no other currently passing test fails when the new skill and command text exist (for example the git and gh write-verb audit in tests/skills/test_worker_contract.py, AUDIT_ROOTS at line 2698, which scans every file under src/superclaude/skills, commands and agents) | Neither card cites that audit; both say "Not checked: a full test run" or "No shell or tests run" | High | UNSTATED, promoted (L3: invariant, sufficiency) |
| A-003 | The issue's Done-when (from the brief) is the bar for "Missing", not the analyst rows of section-04.md | Both cards cite section-04 rows as requirements (R2-1 explicitly) | High | UNSTATED, promoted (L3: boundary of the requirement) |

## Summary
- Total structural differences: 3
- Total content differences: 12
- Total contradictions: 3
- Total unique contributions: 7
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, C-004, A-001, A-002, A-003

## Taxonomy tags (AD-5)
- L1 surface: S-001, C-011, C-012
- L2 structural: S-002, S-003, C-005, C-006, C-009, C-010
- L3 state mechanics (guards, invariants, acceptance checks): C-001, C-002, C-003, C-004, C-007, C-008, A-001, A-002, A-003, X-001, X-002

Total diff points for convergence: 3 + 12 + 3 + 3 = 21 (S, C, X, A).
