<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (reviewer-3 card, opus:refactorer) -->
<!-- Merge date: 2026-12-01 -->

<!-- Source: Base (original, modified) — new title, legend, citation keys and recounted verdict, merged per Change #1 -->
# Merged review card (pre-execution audit, issue 446 plan)

This card merges three reviewer cards: reviewer 1 (sonnet, analyzer), reviewer 2 (haiku, qa) and reviewer 3 (opus, refactorer, the base). It keeps only the findings that survived the debate.

Citation keys used below:

- `plan` = `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-082915/TASK-WF-issueSummary-20261201-082915.md`
- `source.md` = `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-082915/source.md`
- `contract` = `src/superclaude/core/WORKER-CONTRACT.md`
- `test` = `tests/skills/test_worker_contract.py`
- `tech-ref` = `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`
- `reflection-card.md` = `.dev/reflect/pre-issueSummary-20261201083116/artifacts/reflection-card.md`

Grade legend:

- Blocking (Decision): the plan cannot run as written, and someone must choose between fixes.
- Blocking (Missing): something the issue requires is absent from the plan.
- Blocking (Safety): the plan would cause harm if run. (No finding has this grade.)
- Medium: the plan has a real defect that can stop or mislead the run, but it does not miss a requirement.
- Note: worth fixing or knowing; it does not change the verdict.

Verdict: FAIL (2 blocking, 1 medium, 5 notes)

The verdict is FAIL because two Blocking findings stand (B1, B2).

## Findings

<!-- Source: Base (original, modified) — finding 1; fix strengthened per invariant probe INV-001 and INV-004 and the Round 2 reorder consensus, merged per Change #2 -->
### B1. Blocking (Decision): Task 1 breaks the "last bullet" pointer in WC-9

Task 1 adds the new lock sub-bullet "directly after" the private-index sub-bullet, so the new bullet becomes the last bullet of WC-9 (plan:28). The local-commit sub-bullet says the `--commit-tasks` pins "stay within the refs the last bullet of this rule allows" (contract:43). Today that last bullet is the private-index sub-bullet, which allows the `refs/superclaude/implement/` refs (contract:46). After Task 1 the phrase would point at the lock bullet, which allows no refs. Task 1's acceptance criteria keep the existing WC-9 sub-bullets unchanged (plan:38), so the executor may not repair contract:43. The phrase occurs only at contract:43 outside `.dev/`.

Fix: the recommended route is to insert the lock sub-bullet before the private-index sub-bullet (change plan:28 "directly after" to "directly before"). Add to plan:38 a criterion that the private-index sub-bullet stays the last sub-bullet of WC-9, and apply the M1 carve-out in the same edit. The alternative route is to reword contract:43 to name the private-index bullet directly; that route also requires amending plan:38. Choosing the route is the decision.

<!-- Source: Base (original, modified) — finding 2, statement replaced with Variant 2 :10 (four behaviours) and fix extended per invariant probe INV-002 and INV-003, merged per Change #3 -->
### B2. Blocking (Missing): four required behaviours have no contract test

The issue requires a contract test for four behaviours (source.md:11):

1. re-checking after each wait;
2. continuing as soon as the lock is gone;
3. not raising the bound for long hooks;
4. adding no environment change to Orca calls.

Task 1's prose asks for them (plan:30, plan:32). Task 1's acceptance list names none of them (plan:37), and Task 2 pins only the five listed phrases (plan:47, plan:50). `_check_rule` checks only the listed phrases (test:897-898). So deleting those four sentences from the contract would leave every planned check passing.

Fix:

- (a) Add all four as exact phrases to Task 1's acceptance list (plan:37), and quote the same wording verbatim in plan:30-32.
- (b) Change "the five phrases" (plan:47) and "the five new phrases" (plan:50) to "every phrase listed in Task 1's acceptance criteria".
- (c) Use full clauses that are unique in the contract. "Orca calls" already occurs at contract:5 and "is a hint" at contract:149. "checks again", "as soon as", "long hooks" and "environment change" occur nowhere in the contract today.

<!-- Source: Variant 1 (Round 2 rebuttal, new evidence 1; graded Medium by Advocates 2 and 3), merged per Change #4 -->
### M1. Medium: plan:38 freezes the sub-bullet that Task 1 edits

Task 1 removes the last sentence of the private-index sub-bullet (plan:28, contract:46). Yet plan:38 lists "the private-index refs" sub-bullet as unchanged. A literal QA pass cannot accept Task 1.

Fix: carve the removed sentence out of plan:38, in the same plan edit as B1.

<!-- Source: Base (original, modified) — finding 3, regraded Medium to Note, Variant 1 :10 credited as co-finder, merged per Change #5 -->
### N1. Note: two wordings for the age phrase

Task 1's description says "its age taken from the file's modification time" (plan:31). The acceptance criteria require `age from its modification time` (plan:37). Task 2 copies phrases exactly (plan:50). Task 1's own acceptance check would catch a copy of plan:31, so this is a Note. Found by reviewers 1 and 3.

Fix: use `age from its modification time` in plan:31 too.

<!-- Source: Base (original, modified) — note 4 with invariant probe INV-008 sentence appended, merged per Change #6 -->
### N2. Note: Task 2 overstates what the existing removal test proves

`test_rule_check_fails_when_rule_removed` strips all of a rule's phrases at once (test:1276-1283). A per-phrase pattern exists at `test_api_error_check_fails_when_individual_clause_removed` (test:1227-1256). Removing the heading phrase alone already fails the check (test:897-902), so `test_rule_check_fails_when_rule_removed[WC-9]` passes whether or not the new pins exist. Task 2's third criterion (plan:52) is true of `_check_rule` (test:897-898), but no planned test demonstrates it.

<!-- Source: Base (original, restructured) — notes 6 and 7 merged with Variant 1 :12 (U-002) and Variant 1 Round 2 new evidence 3, merged per Change #7 -->
### N3. Note: Task 5's citations are already stale before any edit

Task 5 (plan:84) re-points citations that are already wrong today:

- WC-5 is cited as `:59` on tech-ref:713, but it is at contract:61.
- The lock sentence is cited as `:45` on tech-ref:713, but it is at contract:46.
- `:46` on tech-ref:712 cites WC-10, which is at contract:47. It is not a WC-9 citation, so Task 5 should not touch it.

The executor must re-read the edited contract and must not shift numbers by a fixed offset. plan:84 and plan:87 already ask for that re-read. Other stale numbers outside Task 5's scope stay as they are: tech-ref:292 and tech-ref:325 also cite WC-5 as `:59`. The plan could say so.

<!-- Source: Base (original, light edit) — note 5, failure-reason clause added per invariant probe INV-009, merged per Change #8 -->
### N4. Note: Task 3 tests "inside WC-9" for one phrase only

Task 3 partly repeats Task 2 (plan:58). `_check_rule` searches the whole file (test:897), so "inside WC-9" is tested for one phrase only. The failure companion does not say where to put the old sentence back. If it is put back outside WC-9, the companion fails for the wrong reason.

<!-- Source: Shared assumption A-001 (all advocates QUALIFY) and invariant probe INV-007, merged per Change #9 -->
### N5. Note: phrase pins prove wording only

`RULE_PHRASES` pins are this repo's contract-test form for normative text (test:124, test:891-902). They prove that the wording exists in the file, not that it sits inside WC-9. Scoping the WC-9 pins to the section, with a uniqueness guard like the API-error tests (`body.count(phrase) == 1`, test:1243), would be stronger. Not blocking.

<!-- Source: Base note 8 (C-008) removed: unanimous Drop after Round 2, per Change #10 -->

<!-- Source: Variant 2 :12-14, narrowed by debate (source.md:27-32 span dropped), merged per Change #11 -->
## Note on the audit itself

This note is about the reflect coverage matrix, not the plan. It sits outside the finding count and does not affect the verdict. Grade: Note.

- reflection-card.md:22 (INF-008) cites source.md:19 for the WC-5 mapping. That text is at source.md:20.
- The inferred rows also omit the WC-9 git-write restriction (source.md:19) and "age is a hint, not proof" (source.md:26). Both are covered by the plan's constraints and wording (plan:21, plan:31).

<!-- Source: Base (original, modified) — base list qualified, items added from Variant 1 :14-22 and Variant 2 :16-23, merged per Change #12 -->
## Checked and found no defect

- The old sentence is at contract:46. The WC-5 mapping at contract:61 is unchanged by the plan.
- None of the five new phrases, nor "with the path", appears elsewhere in the contract.
- Task 1 alone keeps the tests passing: the heading phrase and `WC-9` share contract:42, so the same-line rule (test:899-902) holds.
- `RULE_PHRASES["WC-9"]` is at test:124. The helpers `_contract()` (test:887) and `_patched_copy` (test:1207) exist.
- Task 2 needs no new test code for the five planned phrases (test:1047-1049, test:1276-1283; `_patched_copy` at test:1207-1210). B2 still needs more phrases.
- Task 3's section boundary works: `- **WC-10.` starts at contract:47.
- The plan keeps the WC-9 git-write restrictions and the WC-5 mapping (plan:21).
- Only one `index.lock` mention exists in the technical reference (tech-ref:713). Other WC-9 mentions are at tech-ref:190, :320, :712 and :1361.
- Only one tracked copy of the contract exists; `make sync-dev` does not copy `core/` (Makefile:109-163).
- No test pins line numbers in the technical reference.
- The sc-git-protocol safety refusal (safety.md:32) is untouched, as source.md:27 requires.
- Task 5 is in scope (source.md:22).
- All 8 inferred requirements map to a task. Their citations were not all correct; see "Note on the audit itself".

<!-- Source: Base (original, modified) — caveat kept, INV-006 residual line added, merged per Change #12 -->
## Not checked / residuals

- No commands or tests were run.
- INV-006 residual: Task 4's "same four facts" (plan:71, plan:75) omit the no-raise, no-Orca-environment and age-is-a-hint clauses. source.md:11 asks only to align the repeated rule, so this is not a finding.
