# Refactoring Plan: Merge into Base (Variant 1, reviewer-1-card)

## Overview
- Base: Variant 1 (opus:analyzer, reviewer-1-card)
- Incorporating strengths from: Variant 2 (haiku:qa, reviewer-2-card) and the Round 2.5 probe
- Planned changes: 7 (regrade or add findings), plus a re-grade of every base finding by the grading rule
- Risk level: Low (the output is a review verdict; no plan or source file is edited)

Paths used below (P = plan): P = /home/coder/workspaces/worktrees/IronClaude/issue-782/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md. Citations in the merged file are repo-relative to /home/coder/workspaces/worktrees/IronClaude/issue-782.

## Planned Changes

### Change 1: Keep R1-1 as Blocking (Decision) (from Variant 1)
- **Source**: Variant 1, R1-1
- **Target**: merged finding M1 (keep)
- **Rationale**: debate point (a), both advocates agree; P:111 is false for `_OTHER_COMMANDS`.
- **Risk**: Low

### Change 2: Add R2-3 as Blocking (Decision) (from Variant 2)
- **Source**: Variant 2, R2-3
- **Target**: merged finding M2 (insert)
- **Rationale**: debate point (b), both advocates agree; P:105 names a test that passes when the command is removed.
- **Risk**: Low

### Change 3: Merge R1-5 into R2-2 as Blocking (Missing) (from Variant 2, regrading Variant 1's Note)
- **Source**: Variant 2 R2-2 and Variant 1 R1-5
- **Target**: merged finding M3 (one finding, origin both)
- **Rationale**: debate point (c); the carried #806 rule is in the issue's Done-when; only the reverse direction is tested.
- **Risk**: Low

### Change 4: Keep R1-2, R1-3, R1-4 as Medium; regrade F2 (R1 Medium, R2-4 Note) to Medium; add A-002 as Medium (from the probe)
- **Source**: Variant 1, Variant 2, probe INV-001
- **Target**: merged findings M4 to M8
- **Rationale**: debate points (g), (e, R1-3), (h), (f), A-002; Round 2 positions of both advocates.
- **Risk**: Low

### Change 5: Regrade R2-1 (Blocking Missing) to Note (from Variant 1's reading)
- **Source**: Variant 2, R2-1
- **Target**: merged finding M9 (Note)
- **Rationale**: debate point (d); the kill test comes from an analyst row (section-04.md:105) and not from the issue's Done-when; plan line 24 records the deferral; variant 2's advocate withdrew the blocker. Only the re-run sentence stays as a Note.
- **Risk**: Low

### Change 6: Keep R2-5/F4 and F3 as Notes; add probe Notes; drop F1 and F5
- **Source**: Variant 1, Variant 2, probe INV-002, INV-003, INV-004, INV-008
- **Target**: merged findings M10 to M16
- **Rationale**: debate points F1, F3, F5 and the probe dispositions.
- **Risk**: Low

### Change 7: Record reviewer 2's identity as unverified
- **Source**: variant-2-original.md (`model_observed`, `reviewer_model_self_report`)
- **Target**: merged-reflection-verdict.md only (a process note; the YAML keeps its fixed keys)
- **Rationale**: the harness pinned the haiku alias but the reviewer reports itself as OpenAI ChatGPT; no merged grade rests on its identity.
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-004 (d) | Variant 2 grades R2-1 Blocking (Missing) | not in the issue's Done-when; deferral recorded at P:24; the advocate withdrew it |
| C-006 (e, F3) | Variant 2 rejects F3 outright | the convention is real (docs/user-guide/commands.md:101-105), so a Note rather than a drop |
| C-010 (F1) | Variant 1 keeps F1 as Note | dropped: fallback at P:41 and check at P:44 leave no defect |
| C-003 (c) | Variant 1 grades R1-5 Note | Done-when requires the check, so Blocking (Missing) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 to 7 | Low | a mis-grade changes PASS or FAIL only through M1 to M3, each verified in the repository | re-grade the one finding |

## Merged findings to write (exact content for the merge-executor)

```yaml
merged_findings:
  - id: M1
    grade: "Blocking (Decision)"
    claim: "Task 8 says to add the bare word `coordinator` to both `_OTHER_COMMANDS` and `_POST_REFRESH_ADDITIONS`, but `_OTHER_COMMANDS` holds `sc:`-prefixed names that the test compares with `==` to the guide table members, so the bare word fails Task 8's own acceptance run; only `_POST_REFRESH_ADDITIONS` takes the bare name."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:111; tests/core/test_how_we_work_routing_table.py:27-37 and :287-288; tests/recommend/test_routing_refresh.py:37 and :662"
    fix: "Say `sc:coordinator` for `_OTHER_COMMANDS` and `coordinator` for `_POST_REFRESH_ADDITIONS`."
    origin: "R1-1"
    disposition: "confirmed"
    reason: "Re-read: the set holds `sc:closeout`, `sc:git` and others, and the guide row is parsed to `sc:` tokens and compared with `==`; the stated edit is false for one of the two sets (Decision)."
  - id: M2
    grade: "Blocking (Decision)"
    claim: "Task 7 says removing `/sc:coordinator` from the contract sentence makes the removal test fail, but that test (test_never_as_worker_check_fails_when_command_removed) removes the command from a patched copy and passes when the checker raises, so it still passes with the real contract missing the command; the test that fails is test_never_as_worker_list_names_every_listed_command."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:105; tests/skills/test_worker_contract.py:1190-1196, :1362-1363 and :1922-1931"
    fix: "Say that removing the command from the contract sentence fails test_never_as_worker_list_names_every_listed_command, and that the removal test passes by catching the rejection."
    origin: "R2-3"
    disposition: "confirmed"
    reason: "Re-read: `ln.replace` on the real contract is a no-op when the command is absent, so the checker raises and `pytest.raises` passes; the plan's acceptance outcome cannot occur (Decision)."
  - id: M3
    grade: "Blocking (Missing)"
    claim: "The issue's carried #806 rule 'every writing step names a template' is enforced by no planned test: Task 5 checks only that named templates exist and that every template file is named, Task 3's criterion states the converse (a template-naming row writes a file) with no test, and a writing wave could say `none` and pass."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/source.md:11; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:41, :56 and :79"
    fix: "In Tasks 3 and 5 name waves 5, 8 and 9 as the writing waves, assert each names its template and the others name `none`, and add a negative case that replaces a required template with `none`."
    origin: "both (R2-2 and R1-5)"
    disposition: "regraded"
    reason: "R1-5 was a Note and R2-2 a Blocking; the requirement is in the issue's Done-when, so a required behaviour is absent in substance (Missing); the writing waves are already fixed at plan line 41, so the check is practical."
  - id: M4
    grade: "Medium"
    claim: "Task 2 takes each wave's commands from SPEC lines 140 to 158, which include `gh pr merge --match-head-commit` at SPEC.md:157 for wave 7, while its own acceptance rule says no ref contains `gh pr merge`; the ban covers refs only, not the Commands cell of SKILL.md."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:41 and :46; .dev/issues/782/plan-sources/SPEC.md:157"
    fix: "Say wave 7 names only the FR-26 verbs `merge-gate` and `merge`, marked not built, in both the ref and the SKILL.md Commands cell."
    origin: "R1-2"
    disposition: "confirmed"
    reason: "Re-read SPEC.md:157; the explicit acceptance rule wins, nothing named rests on the conflict, so Medium, not Blocking."
  - id: M5
    grade: "Medium"
    claim: "The write-verb audit scans every file under src/superclaude/skills, commands and agents and fails on any unclassified `gh pr`, `gh api` or `git add|commit|push|merge` line, including prohibiting prose; the plan's wave commands and Will Not Do bullets can contain such strings and no task tells the implementer to avoid them or to classify them, and Task 7's acceptance runs the whole file."
    citation: "tests/skills/test_worker_contract.py:2698-2709, :2763-2770 and :4192-4201; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:41, :52, :66 and :104"
    fix: "Add one rule to Tasks 2 to 4 that the new skill, ref and command text holds none of these verb strings, or have Task 7 add `never-worker` rows to WRITE_VERB_CLASSIFICATION."
    origin: "probe INV-001 (debate point A-002; neither card)"
    disposition: "regraded"
    reason: "The probe rated it HIGH; both advocates and the orchestrator grade it Medium because it depends on text not yet written, Task 7's acceptance run catches it with a message listing each line, and the fix is mechanical."
  - id: M6
    grade: "Medium"
    claim: "The developer guide keeps its own copy of the never-as-worker list, which will be stale once Task 7 adds `/sc:coordinator`, and the Constraint forbids editing outside src and tests; no test fails, so it is documentation drift of a safety list."
    citation: "docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:982; tests/skills/test_closeout_protocol.py:3819-3825; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:19"
    fix: "Add that guide line to Task 7 and widen the Constraint to allow it."
    origin: "R1-3"
    disposition: "confirmed"
    reason: "Re-read line 982; the only test that touches it checks `/sc:closeout` alone, so nothing named rests on it (Medium)."
  - id: M7
    grade: "Medium"
    claim: "Decision D08 item 9 puts the glossary line in HOW-WE-WORK.md and in the command text with a pinned test, but the plan keeps it only in the command; the glossary line the plan does name in Task 4 carries item 7's content (Coordinator versus coordinators)."
    citation: ".dev/issues/782/plan-sources/DECISIONS.md:361 and :363; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:22, :66 and :111"
    fix: "Add the D08 glossary line to Task 8's HOW-WE-WORK row with a pinned test, or state that the HOW-WE-WORK half is left to a named later item."
    origin: "R1-4"
    disposition: "confirmed"
    reason: "Re-read D08; the issue's Done-when does not name the guide line, so Medium."
  - id: M8
    grade: "Medium"
    claim: "The Constraint 'Edit only under src/superclaude/ and tests/' contradicts Task 8's required byte copy into plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, which test_routing_plugin_parity.py:38 enforces and which passes today, and it also bars the developer-guide fix of M6."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:19 and :111-115; tests/commands/test_routing_plugin_parity.py:29-38"
    fix: "Name the plugin copy (and the developer-guide line of M6) as allowed exceptions in the Constraint."
    origin: "both (R1 judgement of F2 as Medium, R2-4 as Note)"
    disposition: "regraded"
    reason: "Both advocates settled on Medium after Round 2: the scope rule is wrong in substance on a required path, and Task 8's byte-identity criterion keeps it from Blocking."
  - id: M9
    grade: "Note"
    claim: "The plan defers the runtime kill-and-restart test and states why, but its stub-first rule omits the re-run half of S04-F10 ('a re-run finishes without a second file'), and S04-F10 is still listed as a source row without saying it is partly covered."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:24, :30 and :52; .dev/issues/782/plan-sources/section-04.md:105 and :108; .dev/issues/782/plan-sources/SPEC.md:499"
    fix: "Add 'a re-run finishes the existing incomplete file and never starts a second one' to the stub-first rule and name S15a as the owner of the runtime test."
    origin: "R2-1"
    disposition: "regraded"
    reason: "R2-1 was Blocking (Missing); the kill test comes from an analyst row and not from the issue's Done-when, plan line 24 records the deferral, and variant 2's advocate withdrew the blocker."
  - id: M10
    grade: "Note"
    claim: "Task 3's file-table sentence 'one row per file of Tasks 1 and 2 plus `SKILL.md` is not listed' is garbled."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:52"
    fix: "Write 'one row per file created by Tasks 1 and 2; do not list SKILL.md itself'."
    origin: "both (R2-5; R1 F4 confirmed Note)"
    disposition: "confirmed"
    reason: "Defect of form only."
  - id: M11
    grade: "Note"
    claim: "Every peer command has a row in docs/user-guide/commands.md (and CHANGELOG entries) but the plan adds none for `/sc:coordinator`; nothing requires it and no test fails."
    citation: "docs/user-guide/commands.md:101-105; tests/commands/test_worktrees_command.py:124-141"
    fix: "Optionally add a skeleton-status row to docs/user-guide/commands.md, or leave docs to the item that builds the wave bodies."
    origin: "R1 judgement of F3 (confirmed Medium); R2 rejected"
    disposition: "regraded"
    reason: "Convention only: no Done-when item, no test and no named decision rests on it, and the command is a skeleton."
  - id: M12
    grade: "Note"
    claim: "Task 9 says 'Depends on: Task 3' but its new test reads src/superclaude/commands/coordinator.md (Task 4) and `make verify-sync` is only meaningful after every skill and command edit."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:117-121"
    fix: "Write 'Depends on: Task 3, Task 4' and run `make sync-dev` last."
    origin: "probe INV-002"
    disposition: "regraded"
    reason: "Probe rated Medium; task numbers already give the order and the implementer's first run shows it, so form only."
  - id: M13
    grade: "Note"
    claim: "Task 5 says to copy closeout's file-table helpers with 'the few lines needed', but `_table_paths` ends its slice at `## Repository and GitHub` (absent in the new SKILL.md), the closeout test pins 12 files and scripts/ globs, and its `E-` token regex has no word boundary, so the prefix text `E-COORD-` would read as an unlisted token."
    citation: "tests/skills/test_closeout_protocol.py:3416-3418, :3421-3429 and :3451; .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:79"
    fix: "Say the copied helper ends its slice at `## Waves`, drops the count and the scripts globs, and anchors the `E-` regex."
    origin: "probe INV-003 and INV-008"
    disposition: "regraded"
    reason: "Probe rated Medium and Low; the new test is written by the implementer and its first run shows each point, so nothing named rests on it."
  - id: M14
    grade: "Note"
    claim: "Several acceptance rules (no `gh pr merge`, interrupt, tag or publish in a ref; the wave 0 ref does not say to load Orca's skill; no absolute path, dash or the word 'deployed' in templates) have no named test in Task 5, so they are checked by reading only."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:34, :45-46 and :79"
    fix: "Add one scan test per rule to Task 5, or state that these criteria are checked by review."
    origin: "probe INV-004"
    disposition: "regraded"
    reason: "Probe rated Medium; the rules are acceptance criteria, which are allowed to be checked by review, and the Done-when names none of them (the writing-step half is M3)."
  - id: M15
    grade: "Note"
    claim: "Task 2 leaves 'the nearest of 786, 788 to 795 and 799 to 801 that the issue 716 review assigns, else a later child of 716' vague."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:21, :41 and :44"
    fix: "None; the stated fallback and the acceptance check at line 44 already cover it."
    origin: "R1 judgement of F1 (confirmed Medium); R2 rejected"
    disposition: "dropped"
    reason: "Fails verification as a defect: the fallback contains an issue number that passes the check and plan line 21 calls wave names labels; not counted."
  - id: M16
    grade: "Note"
    claim: "Wave names or labels are provisional (F5)."
    citation: ".dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:21"
    fix: "None."
    origin: "both (R1 and R2 judgements of F5, both rejected)"
    disposition: "dropped"
    reason: "Plan line 21 already says the wave names are labels that later items may rename; not counted."
```

## Review Status
- [x] Auto-approved (default)
- Approved by: auto
- Approval timestamp: 2026-12-03
