<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (haiku:qa) -->
<!-- Merge date: 2026-12-25 -->

<!-- Source: Base (original, modified) - header block and verdict updated per Change #1, using Variant 2 (haiku:qa) lines 6 to 13 and the counts of Change #6 -->
# Reflect Reviewer: Deviation Findings

**Reviewers**: analyzer (sonnet) and qa (haiku)
**Folder the claims were checked against**: `/home/coder/workspaces/worktrees/IronClaude/issue-716`
**Diff scope**: Pre-execution plan review; no implementation diff supplied
**Timestamp**: 2026-12-25 (session date; exact time unavailable)
**Verdict**: FAIL: 13 findings, 5 blocking (M1 to M5), 8 not blocking (M6 to M13)
**Debate result**: agreement 0.80 of a 0.80 threshold, status BLOCKED_BY_INVARIANTS (a serious unanswered question about a hidden assumption) because of INV-001, which is M5 here.

**Words used here**: "plan" is `TASK-WF-issueSummary-20261225-022538.md`; a "Run" is Orca's record that groups a project's workers; `run-use` is the command that binds a session to a Run; "worker rules" is `src/superclaude/core/WORKER-CONTRACT.md`.

**What counts as blocking.** A finding blocks only when correcting it would change a required behaviour, an acceptance check or a named outcome of the plan, when a required deliverable is missing in substance, or when following the text would break a safety boundary.

**What the severities mean here.** MAJOR is a defect of substance. MINOR is a small gap or a wording fault; a MINOR finding never blocks. No finding reaches CRITICAL.

<!-- Source: Base (original, modified) - "Deviations" table replaced and renamed per Change #2, from Variant 2 (haiku:qa) rows 1 and 2, Variant 1 (sonnet:analyzer) F1 and F4, and invariant probe items INV-001, INV-004, INV-009, INV-010 -->
## Why the blocking findings block, and what to change

The full claim and the file citations for each id are in the table under "Merged findings" at the end.

<!-- Source: Variant 1 (sonnet:analyzer), F1 - merged per Change #2 -->
### M1

- **Why it blocks:** An acceptance check: plan line 114 requires a false statement in the guide.
- **What to change:** In plan lines 111 and 114, take `watch` out of the placeholder list and keep the seven files of plan line 20. Let the paragraph say which steps are built. Do not claim that the coordinator is complete.

<!-- Source: Base (original, modified) - Variant 2 row 1 joined with INV-009 per Change #2 -->
### M2

- **Why it blocks:** A required behaviour and an acceptance check: rebinding after every restart or resume.
- **What to change:** In plan lines 54 and 65, say that after every restart or resume the session runs `run-use` on the project's existing Run, also when `run-current` still shows it bound. In lines 58 and 59, add a check and a negative test that fail when only the resume condition is removed. No live restart test is needed.

<!-- Source: Base (original, modified) - Variant 2 row 2 joined with INV-010 per Change #2 -->
### M3

- **Why it blocks:** An acceptance check that cannot pass: `make verify-sync` (plan line 101).
- **What to change:** Add one step to Task 4 that removes the generated `.claude/skills/sc-coordinator-protocol/templates/entry.md`, and name it as the one exception to "not edited by hand" in plan line 25. Do not rewrite the sync command. See M13 before the deletion is admitted.

<!-- Source: Variant 1 (sonnet:analyzer), F4, with INV-004 - merged per Change #2 -->
### M4

- **Why it blocks:** An acceptance check: plan line 79 passes while a clause the owner asked for is gone.
- **What to change:** In plan lines 74 and 79, require the test to pin both clauses (the screen read after every typed send, and the proxy check after a refused connection). Each pinned phrase must occur only in the new bullet, and the test must show that removing either clause alone fails.

<!-- Source: Invariant probe, INV-001 - merged per Change #2 -->
### M5

- **Why it blocks:** A required behaviour: the Run step must run before the later steps.
- **What to change:** Add to Task 2 the edit of both "go to Wave 1" sentences (`SKILL.md:48` and `refs/orca-guide.md:13` in the coordinator skill) so that they send the session to the Run rule step first and then to Wave 1. Add an acceptance check with a negative test that fails when either sentence skips the step.

<!-- Source: Variant 1 (sonnet:analyzer), F2, F3, F5, and invariant probe items INV-002, INV-003, INV-005, INV-008, INV-011 - merged per Change #3 -->
## Repairs for the non-blocking findings

| Merged id | Repair |
|---|---|
| M6 | Say in the step that it is repeated on every restart or resume, and not only after the first Wave 0. Do it in the same edit as M2. |
| M7 | Let Task 5 correct guide lines 48 and 555. Line 555 quotes the command file, so correct `src/superclaude/commands/coordinator.md` line 16 in the same change; Task 4 already edits that line. |
| M8 | Say that the Run id field is left out of this plan. Do not give "read from Orca" as the reason it is not printed. No field has to be added. |
| M9 | Name the source of the port in the bullet: a worker started through ccsession has it in its `ANTHROPIC_BASE_URL`. Say what to do when a worker has no local proxy. |
| M10 | Always run both `run-current` and `run-list` before a worker start. Do it in the same edit as M2. |
| M11 | Put the new bullet after the relayed-Ruling bullet (line 203), or change the two references in lines 198 and 200 to name the rule and not its position. |
| M12 | Say what the order check does when a verb does not occur in `SKILL.md`, and make a missing `worker-start` or `task-create` fail with an AssertionError. |
| M13 | Note in Task 4 that the coordinator may have to ask the person before the template deletion is admitted. |

<!-- Source: Variant 1 (sonnet:analyzer), "Checked and found consistent", lines 24 to 28 - merged per Change #4, replacing the base section "Adherence summary" -->
## Checked and found consistent

These rest on reading and not on a test run.

- The counts 15, 2, 9 and 1 match the accuracy check and add up to 27, and each of the 27 ids stands on a `Covers:` line. That does not mean that every item is planned without a fault.
- The new skill section does not break the startup-order test or the allowed-command test as written. The command table goes from 3 rows to 6, under the limit of 12.
- Removing the report-entry template matches the source file count (14 to 13) and the listed test edits, but the generated copy was missed (M3). The result-block tests do not depend on the rewritten lines.
- Task 4 depends on Task 2, so their two edits to the result-block reference do not collide.

<!-- Source: Base (original, modified) - "Notes" renamed and extended per Change #5, from Variant 2 (haiku:qa) lines 28, 29, 33 and 34, Variant 1 (sonnet:analyzer) line 30, and the limits of debate rounds 1 and 2 -->
## Scope and limits

- The absence of a live restart test is not a finding, and done or dropped items are not to be rebuilt.
- The statuses of the 27 items are the scope baseline; nobody tested them all.
- No test, `make` target or live Orca check was run. Issue 786 on GitHub (the issue the plan cites about the Run id) was not read.
- The four deviation categories (authorized expansion, necessary deviation, drift, regression) are not used, because nothing has been built yet. Read as a forecast, M2 would weaken an existing rule.
- The debate left four points open: whether to sort findings into those four categories, whether to keep a second HIGH, MEDIUM, LOW severity column, how to count what was covered, and whether every blocker can be repaired without an answer from the owner (C-002, C-003, C-004, A-003). None changes a finding.
- Whether a template counts as a "skill file" under the worker rules is open (M13). This card gives no permission to delete a file.

<!-- Source: Base (original, modified) - "Findings block" replaced per Change #6 by the table in the refactoring plan, built from all surviving findings of both variants and the invariant probe -->
## Merged findings

| Merged id | Source | Severity | Blocking | Category | Claim | Citations |
|---|---|---|---|---|---|---|
| M1 | variant-1 F1 | MAJOR | true | contradiction | Task 5 requires the user guide to keep listing `watch` as a placeholder step, but that step is built. Passing the check ships a false statement. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:111-114`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:15-15`; `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:1-36`; `docs/user-guide/commands.md:559-559` |
| M2 | variant-2 F1, INV-009 | MAJOR | true | contradiction | Task 2 accepts plain reuse of a bound Run after a restart, while the worker rules require rebinding with `run-use` after every restart or resume. The planned text checks can pass without that rule. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-59`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:65-65`; `src/superclaude/core/WORKER-CONTRACT.md:106-106`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:74-74` |
| M3 | variant-2 F2, INV-010 | MAJOR | true | unpassable-check | Task 4 deletes the source report-entry template but not its generated copy. The sync command only copies, so the required `make verify-sync` check fails, and the plan forbids editing the copies by hand. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:25-25`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:92-101`; `Makefile:128-141`; `Makefile:196-207` |
| M4 | variant-1 F4, INV-004 | MAJOR | true | other | Task 3 accepts a test that pins only the new bullet's opening words, so the screen read or the proxy check could be deleted and the test would still pass. The file's own negative test blanks all phrases of a rule at once, so it proves nothing about one clause. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74-79`; `tests/skills/test_worker_contract.py:565-574`; `tests/skills/test_worker_contract.py:1436-1447`; `tests/skills/test_worker_contract.py:1914-1921` |
| M5 | INV-001 | MAJOR | true | contradiction | Task 2 puts the Run rule step after Wave 0, but Wave 0 tells the session to go straight to Wave 1 in two places the plan does not edit. A session that follows the text skips the new step, and the planned checks still pass. | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:48-48`; `src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md:13-13`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-59` |
| M6 | INV-002 | MAJOR | false | other | The new step is tied to the end of Wave 0, which runs once, and the skill has no instruction for a resumed session. A resumed session is not told to repeat the step; only the worker rules still require the rebind. | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:40-40`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-54`; `src/superclaude/core/WORKER-CONTRACT.md:106-106` |
| M7 | INV-005, variant-1 F1 | MAJOR | false | contradiction | Guide lines 48 and 555 say that only Wave 0 is built, while the skill says waves 0, 5 and 9 are. Task 5 forbids changing any other paragraph, so the guide would contradict itself after the plan. | `docs/user-guide/commands.md:48-48`; `docs/user-guide/commands.md:555-555`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:15-15`; `src/superclaude/commands/coordinator.md:16-16`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:111-115` |
| M8 | variant-1 F2 | MINOR | false | other | Task 2 replaces "the Run id field waits for issue 786" with "no Run id field is added, because the Run id is always read from Orca". That is a reason not to store the id, not a reason not to print it, and the source lists it as printed. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-54`; `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:34-34`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:72-72`; `.dev/issues/716/accuracy-check.md:30-30` |
| M9 | variant-1 F3 | MINOR | false | other | Task 3 tells the coordinator to probe the worker's own proxy port but does not say where to find it. The launcher sets the address in the worker's `ANTHROPIC_BASE_URL`; whether a coordinator can read it from a live worker was not tested. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74-74`; `src/superclaude/skills/ccsession-tag/ccsession:1391-1395` |
| M10 | variant-1 F5, INV-006 | MINOR | false | contradiction | Task 2 runs `run-list` only when no Run is bound, while the worker rules say to run both `run-current` and `run-list` before any worker start. When a Run is bound, the Run that gets used is the same. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-54`; `src/superclaude/core/WORKER-CONTRACT.md:105-105` |
| M11 | INV-003 | MINOR | false | other | Task 3 inserts the new bullet directly after `Input veto`. Two existing bullets point to "the bullet after Input veto" and mean the relayed-Ruling rule, so both references would point at the wrong rule. | `src/superclaude/core/WORKER-CONTRACT.md:198-203`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74-77` |
| M12 | INV-008 | MINOR | false | other | The planned order check needs the first occurrence of `worker-start`, `task-create` and `dispatch` in `SKILL.md`, but only `worker-start` occurs there today and the plan adds no text with `dispatch`. The plan does not say what the check does when a verb is absent. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:58-58`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:61-61`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:79-79` |
| M13 | INV-011 | MINOR | false | other | The worker rules make a coordinator ask the person before it admits a change that deletes a skill file the issue text does not name. Task 4 deletes a template of the skill and does not mention this possible hold; whether a template counts is not settled. | `src/superclaude/core/WORKER-CONTRACT.md:446-446`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:92-92`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:83-83` |
