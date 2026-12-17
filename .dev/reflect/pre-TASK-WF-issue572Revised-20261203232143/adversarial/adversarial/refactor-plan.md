# Refactoring Plan

## Overview
- Base variant: Variant 2 (`variant-2-original.md`, qa persona, opus class)
- Incorporated: Variant 1 (`variant-1-original.md`), the settled grades of Round 2 and the Round 2.5 probe items INV-005, INV-008, INV-012
- Output: `../merged-card.md`
- Overall risk: Low (a document merge; no code touched)

## Planned Changes

| # | Change | Source | Approach | Rationale |
|---|--------|--------|----------|-----------|
| C-1 | One findings table with id, grade, class, claim, citations, tag; one grade scale (no separate Severity column) | V1 S-001, X-003 | restructure | Both advocates accept one scale |
| C-2 | Merge R1-01 and R2-01 into F-01, Blocking (Missing), with the failing plan lines 132-133 and the spec gap source.md:68 | both | merge | Same defect |
| C-3 | Add R1-02 as F-02, Medium, with Variant 1's dissent noted | V1 | insert | Grade settled by Variant 2's evidence |
| C-4 | Add R1-03 as F-03, Medium, widened by INV-005 to the analysis and modularization templates | V1, probe | insert | Both agree Medium |
| C-5 | Keep R2-04 as F-04 Medium; R2-02, R2-03, R2-05, R2-06, R2-07 as Notes N-01 to N-05; add INV-008 and INV-012 as N-06 and N-07 | V2, probe | insert | Settled grades |
| C-6 | Drop the Variant 2 "sound" claim that every removal search passes | V2 | remove | Withdrawn by its own advocate |

## Final merged finding list (authoritative for the merge)

| ID | Grade | Class | Finding | Citations |
|----|-------|-------|---------|-----------|
| F-01 | Blocking (Missing) | Drift | Task 5 deletes the pytest fixture `rf_team_lead_text` and migrates only its three consumers in the byte-stability class (lines 376, 396, 403); a fourth consumer, `TestPathAExecutionLogHaltBinding.test_fix_cycles_line_contains_halt_verb`, also takes the fixture, so Task 5's pytest checks fail as written; the spec's facts list shares the gap | tests/audit/test_dnsp_all_agents_fail_bypass.py:261-263, 368-410, 638-651; PLAN:121, 132, 133; PKG/source.md:68 |
| F-02 | Medium | Drift | The retire-data guard says to stop if the regeneration lists "any command, skill or agent other than the agents removed so far", but the data module already holds retired commands and skills; read literally it stops ordinary regeneration. The guard's own clause ("instead of changing the expectations") and the acceptance checks make the intent clear, and the generator prints no names, so Medium; the Variant 1 advocate keeps Blocking | src/superclaude/cli/install_retired_data.py:13-38; scripts/gen_retired_install_data.py:233; PLAN:24, 73, 79 |
| F-03 | Medium | Drift | Tasks 3 to 5 rewrite template sentences only "as a live teammate" while their acceptance searches reject every occurrence; the worker template keeps comment and example hits (lines 4, 33-35, 60, 102, 192, 240, 303, 331), and the analysis and modularization templates keep non-teammate hits | src/superclaude/templates/documents/agent_template_worker.md:4, 33-35, 60, 102, 192, 240, 303, 331; src/superclaude/templates/documents/agent_template_analysis.md:684; PLAN:71, 77, 97, 103, 125, 131 |
| F-04 | Medium | Necessary | Task 1's check "a loop that greps the page for each name finds it once as a row" misfires on names inside longer names (`rf-qa` in `rf-qa-qualitative`, `deep-research` in `deep-research-agent`) | PLAN:41; tests/unit/test_cli_install.py:55-66 |
| N-01 | Note | Note | The one-pull-request-per-phase rule is in the Constraints (plan line 20) but no task body repeats it | PLAN:20; PKG/source.md:36 |
| N-02 | Note | Note | The coverage matrix of the reflect run leaves out the spec rules F-07, F-08 and F-09; the plan carries them in lines 20, 21 and 36 | PKG/source.md:58-60; PLAN:20, 21, 36 |
| N-03 | Note | Note | Task 2's quoted replacement leaves out the `**When:** ` label of the real line | src/superclaude/agents/rf-qa.md:306-309; PLAN:52 |
| N-04 | Note | Note | Task 3's changelog heading says "three" before three agents are removed | PLAN:72; CHANGELOG.md:5 |
| N-05 | Note | Note | [INFERRED] `git diff --name-only origin/integration` does not list untracked files, so the Task 1 check depends on when it runs | PLAN:44, 57 |
| N-06 | Note | Note | Line numbers cited in Tasks 4 and 5 for rf-task-researcher and rf-assembler go stale after Task 3 deletes whole lines; the acceptance searches still work | PLAN:85, 111; src/superclaude/agents/rf-task-researcher.md:40, 59; src/superclaude/agents/rf-assembler.md:47 |
| N-07 | Note | Note | The Task 1 page lists 54 files and no later task updates it after the removals | PLAN:32, 41 |

Counts: blocking 1, label_high 1 (reviewer 1 labelled R1-01 HIGH), medium 3, note 7.

## Changes NOT Being Made

| Diff point | Non-base approach | Why rejected |
|------------|-------------------|--------------|
| C-002 grade | Variant 1 keeps R1-02 Blocking | Medium by Variant 2's evidence; dissent recorded in F-02 |
| X-003 | Variant 1 Severity column | One grade scale used |

## Review Status
Auto-approved (non-interactive run).
