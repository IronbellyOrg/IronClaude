```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.64
citations_total: 46
citations_revalidated: 46
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (pre-execution): issue 1188 plan, remove six unused agents

- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-052215/TASK-WF-issueSummary-20261204-052215.md` (17 tasks, 6 phases)
- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-052215/source.md`
- Verdict on the plan: **FAIL for execution as written**: 2 Blocking findings, 3 Medium, 3 Note. The run itself finished normally (`status: success`).
- Tier 2 ran because the spec has no labeled requirement ids (0 parsed, 16 inferred) and the T1 card calibrated at C=0.46. Two reviewers (haiku slot and opus slot; the sonnet slot is the executor class and was excluded), blind calibration (C 0.65 and 0.62; mean 0.64 is reported as `confidence_calibrated`), a two-round adversarial merge (85% convergence) and an invariant probe.
- Tests were not run; every finding is read from the repository.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Delete six agents that no command, skill, core file, hook or cli code names: business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-researcher. | source.md:11 | Task 1 (0.96) |
| INF-002 | Remove their plugin copies | source.md:11 | Task 1 (0.67) |
| INF-003 | every mention in other agents, templates, tests and docs | source.md:11 | Task 8 (0.80); in fact Tasks 3 to 15 |
| INF-004 | refresh pins | source.md:11 | Task 4 (1.00) |
| INF-005 | mark the rows on the dispositions page as removed | source.md:11 | Task 13 (0.80) |
| INF-006 | The accuracy check found the mention lists out of date and a few steps missing. | source.md:11 | none (meta sentence; the missing steps are Task 2 and Task 16) |
| INF-007 | the issue states acceptance criteria (the test-plan grep, pytest run and `make verify-sync`) | source.md:7 | Task 17 (0.92) |
| INF-008 | Names rf-analyst; needs rewording | source.md:19 | Task 8 by the string rule (0.80); belongs to Task 3 |
| INF-009 | Install listings and retired-file registry (the registry step is missing from the issue) | source.md:22 | none by the string rule (best 0.50); covered by Tasks 2 and 5 |
| INF-010 | Name lists, `_MEMORY_PROJECT`, `_RF_WITHOUT_SKILL`, `_BODY_SHA256` pins | source.md:21 | Task 4 (0.67) |
| INF-011 | Further mentions | source.md:23 | none; covered by Tasks 6 and 7 |
| INF-012 | Rows and the 54 count to update | source.md:24 | Task 13 (1.00) |
| INF-013 | Doc mentions outside the issue's test-plan grep | source.md:25 | Task 17 by the string rule (0.63); belongs to Tasks 14 and 15 |
| INF-014 | Many mentions of the rf agents | source.md:20 | none; covered by Tasks 8 to 12 |
| INF-015 | Pattern to copy | source.md:26 | none; covered by Tasks 2, 4 and 16 |
| INF-016 | Six files to delete | source.md:17 | Task 1 (1.00) |

Mechanical union coverage 11 of 16 = 0.6875 (`coverage_pct_union`); parsed coverage is null (0 parsed ids). `S_dev_density` = 5/16 = 0.3125. The five unmapped rows are covered by tasks on the orchestrator's reading (column "Match result"); the string matcher cannot see that. Matrix file: `.dev/reflect/pre-issue1188-20261204052803/artifacts/coverage-matrix.json`.

## Findings

### Finding M1 (Blocking, Task 3): the Task 3 acceptance check cannot pass where it runs

- **Location:** plan line 58 (`.dev/tasks/to-do/TASK-WF-issueSummary-20261204-052215/TASK-WF-issueSummary-20261204-052215.md:58`)
- **Evidence:** the plan reads "`uv run pytest tests/audit/test_dnsp_all_agents_fail_bypass.py -q` still reads rf-qa and passes for it (full pass after Task 6)". The test builds `WRAPPER_SOURCES = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)` (`tests/audit/test_dnsp_all_agents_fail_bypass.py:60-63`), reads every source through one shared fixture (lines 258-260) and checks that every source exists (line 282). Task 1 deletes `rf-analyst.md`; Task 6 comes after Task 3.
- **Consequence:** the Task 3 reviewer cannot get the promised check; after Task 1 the fixture fails before it reaches rf-qa.
- **Fix direction:** move that check to Task 6, or have Task 3 also change `WRAPPER_SOURCES`; add `Depends on: Task 6` where the check stays.

### Finding M2 (Blocking, Task 14): Task 14 deletes three command rows instead of editing them

- **Location:** `docs/user-guide/agents.md:846`, `:849`, `:850`; plan lines 156 and 21
- **Evidence:** line 846 reads "/sc:document | technical-writer | Domain specialists, learning-guide"; line 849 "/sc:explain | learning-guide | technical-writer, domain specialists"; line 850 "/sc:research | deep-research-agent | Technical specialists, learning-guide". The three commands still exist (for example `src/superclaude/commands/explain.md`). The plan's own Constraints say to drop only the entry (plan line 21).
- **Consequence:** following Task 14 as written removes the agent mapping of three live commands, and Task 14's grep check still passes, so nothing catches the loss.
- **Fix direction:** edit, not delete, rows 846, 849 and 850: drop learning-guide from the supporting cells of 846 and 850, give row 849 a replacement primary agent (socratic-mentor or technical-writer); add an acceptance check that every `/sc:` command row present before Task 14 is present afterwards.

### Finding M3 (Medium, Task 11): the gate-count floor wording over-generalises

- **Location:** plan line 128; `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:789-791`, `:812-814`
- **Evidence:** the plan says to keep "each gate's total agent count and floor (5 intermediate, 6 output or final)", while the standard intermediate gate states a total of three agents (template line 790, line 813). The operative clause "keep each gate's total" plus the per-row sum check give a clear primary reading.
- **Consequence:** an executor may raise the standard gate to five agents or ignore the floor; ambiguity, not an unpassable check.
- **Fix direction:** reword so each row keeps its own total and the 5 and 6 floors apply only to the rows that already state them.

### Finding M4 (Medium, Tasks 3, 11, 17): missing `Depends on` lines

- **Location:** plan lines 183 and 126-132
- **Evidence:** line 183 reads "Depends on: Task 16"; the Task 11 block has no `Depends on` line and its check runs `tests/audit` (line 132); Task 3's check needs Task 6 (M1).
- **Consequence:** an executor that schedules by `Depends on` instead of task number can run the final gate or Task 11's check too early. With strict numeric order it works.
- **Fix direction:** add `Depends on: Task 6` to Task 11 (and to Task 3 if its check stays); make Task 17's line cover Tasks 3 to 15.

### Finding M5 (Medium, conditional, Task 17): stale dev copies could fail `make verify-sync`

- **Location:** `Makefile:126-130`, `:218-225`; plan lines 25 and 185
- **Evidence:** `make sync-dev` copies files and never deletes (Makefile line 129, a plain `cp`); `make verify-sync` prints "MISSING in src/superclaude/agents/" and sets drift when a dev copy has no source (line 223). The plan names no step for leftover dev copies. The dev agents folder does not exist in this worktree today.
- **Consequence:** only in a checkout where `make sync-dev` ran before Task 1; then Task 17's `make verify-sync` fails and the plan does not say how to fix it.
- **Fix direction:** state that leftover dev copies of the six agents are removed by hand, unstaged, before `make verify-sync`.

### Finding M6 (Note, Task 13): wrong line number for a quoted sentence

- **Location:** `docs/developer-guide/agent-dispositions.md:9`, `:11`
- **Evidence:** Task 13 places the "A remove row is only a proposal" sentence at line 11; it is at line 9 (line 11 is "Notes on the searches:").
- **Consequence:** form only; the quoted text identifies the right sentence.
- **Fix direction:** correct the line number or drop it.

### Finding M7 (Note, Task 4): more "20 agents" wording than the plan lists

- **Location:** `tests/agents/test_agent_frontmatter_policy.py:22`, `:142`, `:150`, `:155`, `:210`
- **Evidence:** Task 4 updates only the comment at line 22; the docstring at line 142 and the messages at lines 150 and 155 still say 20, and the test `test_three_rf_agents_have_no_skill_tool` (line 210) covers two agents after the change.
- **Consequence:** misleading failure text; no assertion is affected.
- **Fix direction:** update the wording at lines 142, 150, 155 and decide whether to rename the test at line 210.

### Finding M8 (Note, Task 12): no pytest check on templates that the fixtures list

- **Location:** `tests/skills/test_review_severity_rule.py:274-280`
- **Evidence:** the fixture rows are decided by text presence (`row["old"] in text or row["new"] not in text`), so line shifts are harmless; Task 12 edits fixture-listed templates but its acceptance has no pytest run.
- **Consequence:** a text change in a fixture-listed template could go unchecked until Task 17. Low.
- **Fix direction:** add a pytest acceptance check to Task 12.

## Reachability & Oracle Admissibility

Not applicable (UC-1); `reachability_*` fields omitted.

## Recommendations

### Recommendation R-001: Make Task 3's check passable
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-052215/TASK-WF-issueSummary-20261204-052215.md`
- **Change:** in Task 3, drop the `test_dnsp_all_agents_fail_bypass.py` acceptance bullet (line 58) and put it in Task 6, or add `WRAPPER_SOURCES` to Task 3; add `Depends on: Task 6` where it stays.
- **Verifier:** re-read Task 3 and Task 6; a check named in a task passes at the position where that task runs.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Edit the three command rows in Task 14
- **File:** same plan file, Task 14 (lines 154-160)
- **Change:** replace "remove the ... rows at lines 826, 835, 846, 849 and 850" by: delete the Frontend (826) and Learning (835) keyword rows; edit rows 846, 849 and 850; add an acceptance bullet that every `/sc:` command row present before Task 14 is still present.
- **Verifier:** `git grep -n "/sc:explain" -- docs/user-guide/agents.md` still prints a row after the task.
- **Linked deviation(s):** M2
- **Priority:** P0

### Recommendation R-003: Fix the Task 11 floor wording
- **File:** same plan file, Task 11 (line 128)
- **Change:** limit the "(5 intermediate, 6 output or final)" floors to the rows that already state them; keep lite 2 and standard 3.
- **Verifier:** read Task 11 against `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:789-791`.
- **Linked deviation(s):** M3
- **Priority:** P1

### Recommendation R-004: Complete the `Depends on` lines
- **File:** same plan file, Tasks 3, 11, 17
- **Change:** add `Depends on: Task 6` to Task 11 (and Task 3 if needed); Task 17 depends on Tasks 3 to 15.
- **Verifier:** every task whose acceptance runs `tests/audit` or `make verify-sync` names the tasks that make it pass.
- **Linked deviation(s):** M4
- **Priority:** P1

### Recommendation R-005: Say what to do with stale dev copies
- **File:** same plan file, Task 17 (line 185)
- **Change:** add one sentence: leftover dev copies of the six agents are removed by hand, unstaged, before `make verify-sync`.
- **Verifier:** `make verify-sync` exits 0 in a checkout where `make sync-dev` ran earlier.
- **Linked deviation(s):** M5
- **Priority:** P1

### Recommendation R-006: Tidy the notes
- **File:** same plan file, Tasks 4, 12, 13
- **Change:** correct the Task 13 line number (9); list the other "20" wording in Task 4; add a pytest acceptance bullet to Task 12.
- **Verifier:** re-read the three tasks.
- **Linked deviation(s):** M6, M7, M8
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 0` = n/a

## Limits of this review

- Tests were not run; no `uv run pytest` or `make` command was executed.
- The input tree hash covers the plan and the spec only; the repository files the plan names were not hashed (they are not edited during review).
- Reviewer 2 needed a second run: the first run hit its turn limit before it returned a card, and the second run is the card used.
- The first-card step (T1) and the coverage matcher ran inline in the orchestrator; the `requirements-analyst` agent was not used.
- The executor class (sonnet slot) equals the calibrator class: the three-way partition is degraded.
- Reviewer 1 reports itself as "GPT-5.5" while its card header pins `claude-gw-tier2`; the discrepancy is not resolved.
