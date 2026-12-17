<!-- Provenance: This document was produced by /sc:adversarial (Mode A, depth standard) -->
<!-- Base: Variant 1 (opus:analyzer, reviewer-1-card) -->

# Merged reflection verdict: plan TASK-WF-issueSummary-20261203-080938 (issue 782)

## Verdict

FAIL. Three Blocking findings stand:

- M1 (Decision): Task 8 tells the implementer to put the bare word `coordinator` into `_OTHER_COMMANDS`, but that set holds `sc:`-prefixed names, so the task's own acceptance run fails.
- M2 (Decision): Task 7 says the removal test fails when `/sc:coordinator` is taken out of the contract sentence, but that test passes in that case; the test that fails is a different one.
- M3 (Missing): The issue's carried rule that every writing step names a template is checked by no planned test, so a writing wave could say `none` and pass.

## Counts

- Blocking: 3
- Medium: 5
- Note: 6 (counted without dropped)
- Dropped: 2
- Convergence: 0.90
- Base variant: 1 (opus:analyzer, reviewer-1-card)

## Findings

Citations are repo-relative to /home/coder/workspaces/worktrees/IronClaude/issue-782. The plan file is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md`.

### Blocking

#### M1
<!-- Source: Variant 1 (base original), R1-1 -->
- **Grade**: Blocking (Decision). The plan states an edit that is false for one of the two sets, so a decision in the plan is wrong.
- **Claim**: Task 8 says to add the bare word `coordinator` to both `_OTHER_COMMANDS` and `_POST_REFRESH_ADDITIONS`, but `_OTHER_COMMANDS` holds `sc:`-prefixed names that the test compares with `==` to the guide table members, so the bare word fails Task 8's own acceptance run; only `_POST_REFRESH_ADDITIONS` takes the bare name.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:111; tests/core/test_how_we_work_routing_table.py:27-37 and :287-288; tests/recommend/test_routing_refresh.py:37 and :662
- **Fix**: Say `sc:coordinator` for `_OTHER_COMMANDS` and `coordinator` for `_POST_REFRESH_ADDITIONS`.
- **Origin**: R1-1
- **Disposition**: confirmed
- **Reason**: Re-read: the set holds `sc:closeout`, `sc:git` and others, and the guide row is parsed to `sc:` tokens and compared with `==`; the stated edit is false for one of the two sets (Decision).

#### M2
<!-- Source: Variant 2, R2-3 (inserted) -->
- **Grade**: Blocking (Decision). The plan's stated acceptance outcome cannot occur.
- **Claim**: Task 7 says removing `/sc:coordinator` from the contract sentence makes the removal test fail, but that test (test_never_as_worker_check_fails_when_command_removed) removes the command from a patched copy and passes when the checker raises, so it still passes with the real contract missing the command; the test that fails is test_never_as_worker_list_names_every_listed_command.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:105; tests/skills/test_worker_contract.py:1190-1196, :1362-1363 and :1922-1931
- **Fix**: Say that removing the command from the contract sentence fails test_never_as_worker_list_names_every_listed_command, and that the removal test passes by catching the rejection.
- **Origin**: R2-3
- **Disposition**: confirmed
- **Reason**: Re-read: `ln.replace` on the real contract is a no-op when the command is absent, so the checker raises and `pytest.raises` passes; the plan's acceptance outcome cannot occur (Decision).

#### M3
<!-- Source: Variant 2, R2-2 merged with Variant 1, R1-5 (regraded from Note) -->
- **Grade**: Blocking (Missing). A requirement in the issue's Done-when is absent in substance.
- **Claim**: The issue's carried #806 rule 'every writing step names a template' is enforced by no planned test: Task 5 checks only that named templates exist and that every template file is named, Task 3's criterion states the converse (a template-naming row writes a file) with no test, and a writing wave could say `none` and pass.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/source.md:11; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:41, :56 and :79
- **Fix**: In Tasks 3 and 5 name waves 5, 8 and 9 as the writing waves, assert each names its template and the others name `none`, and add a negative case that replaces a required template with `none`.
- **Origin**: both (R2-2 and R1-5)
- **Disposition**: regraded
- **Reason**: R1-5 was a Note and R2-2 a Blocking; the requirement is in the issue's Done-when, so a required behaviour is absent in substance (Missing); the writing waves are already fixed at plan line 41, so the check is practical.

### Medium

#### M4
<!-- Source: Variant 1 (base original), R1-2 -->
- **Grade**: Medium
- **Claim**: Task 2 takes each wave's commands from SPEC lines 140 to 158, which include `gh pr merge --match-head-commit` at SPEC.md:157 for wave 7, while its own acceptance rule says no ref contains `gh pr merge`; the ban covers refs only, not the Commands cell of SKILL.md.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:41 and :46; .dev/issues/782/plan-sources/SPEC.md:157
- **Fix**: Say wave 7 names only the FR-26 verbs `merge-gate` and `merge`, marked not built, in both the ref and the SKILL.md Commands cell.
- **Origin**: R1-2
- **Disposition**: confirmed
- **Reason**: Re-read SPEC.md:157; the explicit acceptance rule wins, nothing named rests on the conflict, so Medium, not Blocking.

#### M5
<!-- Source: Round 2.5 probe INV-001 (debate point A-002; neither card) -->
- **Grade**: Medium
- **Claim**: The write-verb audit scans every file under src/superclaude/skills, commands and agents and fails on any unclassified `gh pr`, `gh api` or `git add|commit|push|merge` line, including prohibiting prose; the plan's wave commands and Will Not Do bullets can contain such strings and no task tells the implementer to avoid them or to classify them, and Task 7's acceptance runs the whole file.
- **Citation**: tests/skills/test_worker_contract.py:2698-2709, :2763-2770 and :4192-4201; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:41, :52, :66 and :104
- **Fix**: Add one rule to Tasks 2 to 4 that the new skill, ref and command text holds none of these verb strings, or have Task 7 add `never-worker` rows to WRITE_VERB_CLASSIFICATION.
- **Origin**: probe INV-001 (debate point A-002; neither card)
- **Disposition**: regraded
- **Reason**: The probe rated it HIGH; both advocates and the orchestrator grade it Medium because it depends on text not yet written, Task 7's acceptance run catches it with a message listing each line, and the fix is mechanical.

#### M6
<!-- Source: Variant 1 (base original), R1-3 -->
- **Grade**: Medium
- **Claim**: The developer guide keeps its own copy of the never-as-worker list, which will be stale once Task 7 adds `/sc:coordinator`, and the Constraint forbids editing outside src and tests; no test fails, so it is documentation drift of a safety list.
- **Citation**: docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:982; tests/skills/test_closeout_protocol.py:3819-3825; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:19
- **Fix**: Add that guide line to Task 7 and widen the Constraint to allow it.
- **Origin**: R1-3
- **Disposition**: confirmed
- **Reason**: Re-read line 982; the only test that touches it checks `/sc:closeout` alone, so nothing named rests on it (Medium).

#### M7
<!-- Source: Variant 1 (base original), R1-4 -->
- **Grade**: Medium
- **Claim**: Decision D08 item 9 puts the glossary line in HOW-WE-WORK.md and in the command text with a pinned test, but the plan keeps it only in the command; the glossary line the plan does name in Task 4 carries item 7's content (Coordinator versus coordinators).
- **Citation**: .dev/issues/782/plan-sources/DECISIONS.md:361 and :363; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:22, :66 and :111
- **Fix**: Add the D08 glossary line to Task 8's HOW-WE-WORK row with a pinned test, or state that the HOW-WE-WORK half is left to a named later item.
- **Origin**: R1-4
- **Disposition**: confirmed
- **Reason**: Re-read D08; the issue's Done-when does not name the guide line, so Medium.

#### M8
<!-- Source: Variant 1 (base, F2 as Medium) regraded with Variant 2, R2-4 (Note) -->
- **Grade**: Medium
- **Claim**: The Constraint 'Edit only under src/superclaude/ and tests/' contradicts Task 8's required byte copy into plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, which test_routing_plugin_parity.py:38 enforces and which passes today, and it also bars the developer-guide fix of M6.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:19 and :111-115; tests/commands/test_routing_plugin_parity.py:29-38
- **Fix**: Name the plugin copy (and the developer-guide line of M6) as allowed exceptions in the Constraint.
- **Origin**: both (R1 judgement of F2 as Medium, R2-4 as Note)
- **Disposition**: regraded
- **Reason**: Both advocates settled on Medium after Round 2: the scope rule is wrong in substance on a required path, and Task 8's byte-identity criterion keeps it from Blocking.

### Note

#### M9
<!-- Source: Variant 2, R2-1 (regraded from Blocking Missing, following Variant 1's reading) -->
- **Grade**: Note
- **Claim**: The plan defers the runtime kill-and-restart test and states why, but its stub-first rule omits the re-run half of S04-F10 ('a re-run finishes without a second file'), and S04-F10 is still listed as a source row without saying it is partly covered.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:24, :30 and :52; .dev/issues/782/plan-sources/section-04.md:105 and :108; .dev/issues/782/plan-sources/SPEC.md:499
- **Fix**: Add 'a re-run finishes the existing incomplete file and never starts a second one' to the stub-first rule and name S15a as the owner of the runtime test.
- **Origin**: R2-1
- **Disposition**: regraded
- **Reason**: R2-1 was Blocking (Missing); the kill test comes from an analyst row and not from the issue's Done-when, plan line 24 records the deferral, and variant 2's advocate withdrew the blocker.

#### M10
<!-- Source: Variant 2, R2-5 and Variant 1, F4 (both Note) -->
- **Grade**: Note
- **Claim**: Task 3's file-table sentence 'one row per file of Tasks 1 and 2 plus `SKILL.md` is not listed' is garbled.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:52
- **Fix**: Write 'one row per file created by Tasks 1 and 2; do not list SKILL.md itself'.
- **Origin**: both (R2-5; R1 F4 confirmed Note)
- **Disposition**: confirmed
- **Reason**: Defect of form only.

#### M11
<!-- Source: Variant 1 (base), F3 regraded from Medium; Variant 2 rejected it -->
- **Grade**: Note
- **Claim**: Every peer command has a row in docs/user-guide/commands.md (and CHANGELOG entries) but the plan adds none for `/sc:coordinator`; nothing requires it and no test fails.
- **Citation**: docs/user-guide/commands.md:101-105; tests/commands/test_worktrees_command.py:124-141
- **Fix**: Optionally add a skeleton-status row to docs/user-guide/commands.md, or leave docs to the item that builds the wave bodies.
- **Origin**: R1 judgement of F3 (confirmed Medium); R2 rejected
- **Disposition**: regraded
- **Reason**: Convention only: no Done-when item, no test and no named decision rests on it, and the command is a skeleton.

#### M12
<!-- Source: Round 2.5 probe INV-002 -->
- **Grade**: Note
- **Claim**: Task 9 says 'Depends on: Task 3' but its new test reads src/superclaude/commands/coordinator.md (Task 4) and `make verify-sync` is only meaningful after every skill and command edit.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:117-121
- **Fix**: Write 'Depends on: Task 3, Task 4' and run `make sync-dev` last.
- **Origin**: probe INV-002
- **Disposition**: regraded
- **Reason**: Probe rated Medium; task numbers already give the order and the implementer's first run shows it, so form only.

#### M13
<!-- Source: Round 2.5 probe INV-003 and INV-008 -->
- **Grade**: Note
- **Claim**: Task 5 says to copy closeout's file-table helpers with 'the few lines needed', but `_table_paths` ends its slice at `## Repository and GitHub` (absent in the new SKILL.md), the closeout test pins 12 files and scripts/ globs, and its `E-` token regex has no word boundary, so the prefix text `E-COORD-` would read as an unlisted token.
- **Citation**: tests/skills/test_closeout_protocol.py:3416-3418, :3421-3429 and :3451; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:79
- **Fix**: Say the copied helper ends its slice at `## Waves`, drops the count and the scripts globs, and anchors the `E-` regex.
- **Origin**: probe INV-003 and INV-008
- **Disposition**: regraded
- **Reason**: Probe rated Medium and Low; the new test is written by the implementer and its first run shows each point, so nothing named rests on it.

#### M14
<!-- Source: Round 2.5 probe INV-004 -->
- **Grade**: Note
- **Claim**: Several acceptance rules (no `gh pr merge`, interrupt, tag or publish in a ref; the wave 0 ref does not say to load Orca's skill; no absolute path, dash or the word 'deployed' in templates) have no named test in Task 5, so they are checked by reading only.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:34, :45-46 and :79
- **Fix**: Add one scan test per rule to Task 5, or state that these criteria are checked by review.
- **Origin**: probe INV-004
- **Disposition**: regraded
- **Reason**: Probe rated Medium; the rules are acceptance criteria, which are allowed to be checked by review, and the Done-when names none of them (the writing-step half is M3).

### Dropped

#### M15
<!-- Source: Variant 1 (base), F1 (dropped) -->
- **Grade**: Note (not counted)
- **Claim**: Task 2 leaves 'the nearest of 786, 788 to 795 and 799 to 801 that the issue 716 review assigns, else a later child of 716' vague.
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:21, :41 and :44
- **Fix**: None; the stated fallback and the acceptance check at line 44 already cover it.
- **Origin**: R1 judgement of F1 (confirmed Medium); R2 rejected
- **Disposition**: dropped
- **Reason**: Fails verification as a defect: the fallback contains an issue number that passes the check and plan line 21 calls wave names labels; not counted.

#### M16
<!-- Source: Variant 1 and Variant 2, F5 (both rejected, dropped) -->
- **Grade**: Note (not counted)
- **Claim**: Wave names or labels are provisional (F5).
- **Citation**: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:21
- **Fix**: None.
- **Origin**: both (R1 and R2 judgements of F5, both rejected)
- **Disposition**: dropped
- **Reason**: Plan line 21 already says the wave names are labels that later items may rename; not counted.

## Disputed points settled

| Point | Ruling | Evidence |
|-------|--------|----------|
| (a) | Variant 1 right, Blocking (Decision), M1 | Plan line 111 is false for `_OTHER_COMMANDS`, which holds `sc:`-prefixed names compared with `==` (tests/core/test_how_we_work_routing_table.py:27-37 and :287-288). |
| (b) | Variant 2 right, Blocking (Decision), M2 | Plan line 105 names a test that passes when the command is removed (tests/skills/test_worker_contract.py:1190-1196, :1362-1363 and :1922-1931). |
| (c) | Variant 2's grade, Blocking (Missing), M3 with R1-5 merged | The carried #806 rule is in the issue's Done-when (source.md:11); only the reverse direction is tested (plan lines 41, 56 and 79). |
| (d) | Note, M9, not Blocking | The kill test comes from analyst row section-04.md:105, not from the issue's Done-when, and plan line 24 records the deferral. |
| (e) | R1-3 Medium (M6) and F3 Note (M11) | Nothing requires the docs and no passing test breaks. |
| (f) | Medium, M8 | tests/commands/test_routing_plugin_parity.py:38 enforces the plugin copy that the Constraint forbids. |
| (g) | Medium, M4 | SPEC.md:157 carries `gh pr merge` while the plan's acceptance rule bans it in refs. |
| (h) | Medium, M7 | DECISIONS.md D08 item 9 puts the glossary line in HOW-WE-WORK.md; the issue's Done-when does not name it. |
| F1 | Dropped, M15 | The fallback at plan line 41 and the check at line 44 leave no defect. |
| F3 | Note, M11 | Convention in docs/user-guide/commands.md:101-105 is real, but no requirement or test rests on it. |
| A-002 | Medium, M5 | Probe INV-001 rated HIGH; the advocates and the orchestrator grade Medium because the text is not yet written and Task 7's run catches it. |

## Process notes

- Reviewer 2's self-report names a non-Anthropic vendor ("OpenAI ChatGPT; exact backend model identifier is not exposed"), so its identity is unverified and no merged grade rests on it.
- The Round 2.5 invariant gate was BLOCKED_BY_INVARIANTS: INV-001 and INV-009 were rated HIGH by the probe. They are carried as Medium M5 and listed under unaddressed_invariants of the return contract.
- No test was run by any agent, so a full test run is unverified.
- Both reviewers' cards were read-only reviews.
- Convergence is 0.90 (19 of 21 diff points).
