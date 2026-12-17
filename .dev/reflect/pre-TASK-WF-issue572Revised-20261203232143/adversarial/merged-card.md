# Merged reviewer card: UC-1 pre-execution review of the revised plan

Key: PLAN = .dev/tasks/to-do/TASK-WF-issue572Revised-20261203-231740/TASK-WF-issue572Revised-20261203-231740.md; PKG = .dev/tasks/to-do/TASK-WF-issue572Revised-20261203-231740

## Header

- finding_counts: blocking 1, label_high 1, medium 3, note 7
- verdict: FAIL (one blocking finding)
- base variant: 2
- convergence: 94%
- grade scale: Blocking / Medium / Note (one scale; no separate Severity column)
- Spec: PKG/source.md. Plan: PLAN.

## Findings

### F-01: one Task 5 test still uses the fixture the plan deletes
- **id:** F-01
- **grade:** Blocking (Missing)
- **class:** Drift
- **claim:** Task 5 deletes the pytest fixture `rf_team_lead_text` and migrates only its three consumers in the byte-stability class (lines 376, 396, 403). A fourth consumer, `TestPathAExecutionLogHaltBinding.test_fix_cycles_line_contains_halt_verb`, also takes the fixture, so Task 5's pytest checks fail as written: `uv run pytest tests/audit/test_dnsp_all_agents_fail_bypass.py -q` (plan line 132) and the full pytest run (plan line 133). The spec's facts list shares the gap (it counts only the byte-stability tests at lines 376 to 410).
- **citations:** tests/audit/test_dnsp_all_agents_fail_bypass.py:261-263, 368-410, 638-651; PLAN:121, 132, 133; PKG/source.md:68
- **provenance:** [both V1 (R1-01) and V2 (R2-01)]

### F-02: the retire-data guard stops ordinary regeneration if read literally
- **id:** F-02
- **grade:** Medium
- **class:** Drift
- **claim:** The retire-data guard says to stop if the regeneration lists "any command, skill or agent other than the agents removed so far", but the data module already holds retired commands and skills; read literally it stops ordinary regeneration. The guard's own clause ("instead of changing the expectations") and the acceptance checks make the intent clear, and the generator prints no names, so Medium.
- **Dissent:** the Variant 1 advocate keeps Blocking; the debate settled Medium.
- **citations:** src/superclaude/cli/install_retired_data.py:13-38; scripts/gen_retired_install_data.py:233; PLAN:24, 73, 79
- **provenance:** [V1 (R1-02) found it; V2 evidence settled the grade]

### F-03: template cleanup is narrower than the acceptance searches
- **id:** F-03
- **grade:** Medium
- **class:** Drift
- **claim:** Tasks 3 to 5 rewrite template sentences only "as a live teammate" while their acceptance searches reject every occurrence. The worker template keeps comment and example hits (lines 4, 33-35, 60, 102, 192, 240, 303, 331), and the analysis and modularization templates keep non-teammate hits.
- **citations:** src/superclaude/templates/documents/agent_template_worker.md:4, 33-35, 60, 102, 192, 240, 303, 331; src/superclaude/templates/documents/agent_template_analysis.md:684; src/superclaude/templates/modularization-template-review/pipeline-complete_report_template.md:22, 24, 29, 48; src/superclaude/templates/modularization-template-review/track-scope-map_template.md:22, 24, 29, 48; PLAN:71, 77, 97, 103, 125, 131
- **provenance:** [V1 (R1-03); widened by probe INV-005]

### F-04: Task 1's "finds it once" check misfires on names inside longer names
- **id:** F-04
- **grade:** Medium
- **class:** Necessary
- **claim:** Task 1's check "a loop that greps the page for each name finds it once as a row" misfires on names inside longer names (`rf-qa` in `rf-qa-qualitative`, `deep-research` in `deep-research-agent`).
- **citations:** PLAN:41; tests/unit/test_cli_install.py:55-66
- **provenance:** [V2 (R2-04)]

### N-01: the one-pull-request-per-phase rule is only a Constraint
- **id:** N-01
- **grade:** Note
- **class:** Note
- **claim:** The one-pull-request-per-phase rule is in the Constraints (plan line 20) but no task body repeats it.
- **citations:** PLAN:20; PKG/source.md:36
- **provenance:** [V2 (R2-02), regraded Note in the debate]

### N-02: the coverage matrix leaves out three spec rules
- **id:** N-02
- **grade:** Note
- **class:** Note
- **claim:** The coverage matrix of the reflect run leaves out the spec rules F-07, F-08 and F-09; the plan carries them in lines 20, 21 and 36.
- **citations:** PKG/source.md:58-60; PLAN:20, 21, 36; .dev/reflect/pre-TASK-WF-issue572Revised-20261203232143/reviewer-briefs/reviewer-2.md:20
- **provenance:** [V2 (R2-03), regraded Note in the debate]

### N-03: Task 2's quoted replacement drops the line's label
- **id:** N-03
- **grade:** Note
- **class:** Note
- **claim:** Task 2's quoted replacement leaves out the `**When:** ` label of the real line.
- **citations:** src/superclaude/agents/rf-qa.md:306-309; PLAN:52
- **provenance:** [V2 (R2-05)]

### N-04: the changelog heading says "three" before three agents are removed
- **id:** N-04
- **grade:** Note
- **class:** Note
- **claim:** Task 3's changelog heading says "three" before three agents are removed.
- **citations:** PLAN:72; CHANGELOG.md:5
- **provenance:** [V2 (R2-06)]

### N-05: Task 1's diff check depends on when it runs
- **id:** N-05
- **grade:** Note
- **class:** Note
- **claim:** [INFERRED] `git diff --name-only origin/integration` does not list untracked files, so the Task 1 check depends on when it runs.
- **citations:** PLAN:44, 57
- **provenance:** [V2 (R2-07)]

### N-06: line numbers cited in Tasks 4 and 5 go stale after Task 3
- **id:** N-06
- **grade:** Note
- **class:** Note
- **claim:** Line numbers cited in Tasks 4 and 5 for rf-task-researcher and rf-assembler go stale after Task 3 deletes whole lines; the acceptance searches still work.
- **citations:** PLAN:71, 97, 125; src/superclaude/agents/rf-task-researcher.md:40, 59; src/superclaude/agents/rf-assembler.md:47
- **provenance:** [probe INV-008]

### N-07: the Task 1 page is not updated after the removals
- **id:** N-07
- **grade:** Note
- **class:** Note
- **claim:** The Task 1 page lists 54 files and no later task updates it after the removals.
- **citations:** PLAN:32, 41
- **provenance:** [probe INV-012]

## What I checked and found sound

Ids in this section ("first review") refer to the first review's finding list, not to the ids in this card. The base card's claim that every removal task's acceptance search can find nothing after that task's edits was withdrawn in the debate and is not repeated here.

**First-review items that are fixed in task bodies and acceptance checks, not only in Constraints:**
- First-review F-02 (review-severity fixture): rows C-012 to C-016 and C-017, and `handled_elsewhere` lines 498, 500, 512, 513 and 514, match the plan. The row count pin is at line 285. `.dev/review-severity-rule/cap-edits.yaml` exists. Other rows still carry the at-cap clause, so `test_d` keeps passing.
- First-review F-03 (hidden-input guard test): the constant (lines 62-64), the existence test (lines 129-130) and the builder class (line 138) match the plan.
- First-review F-04 (retire data timing): the generator has `--tag` and `--check`. The test file has the expected-names tuple at line 170, the comment at lines 135-136, and the generator-output comparison at lines 127-132.
- First-review F-05 (Task 1 search): the callers search leaves out tests. Eval suites are covered through `src/superclaude/cli`.

**First-review F-09, F-10 and F-11:**
- F-09: implement-retry-adviser (`sc-implement-protocol/refs/retry.md`) and pm-agent (`commands/pm.md`) both have callers, so the plan's rule gives them `refactor`.
- F-10 is covered as REQ-011 in Task 3.
- F-11: copying the fixture line verbatim is compatible with `_find_fix_cycles_line`'s "exactly once" assertion. Neither rf-analyst nor rf-qa already has a line starting with `- **Fix Cycles**: `.

**Other test pins:**
- The body pins exist at `tests/agents/test_agent_frontmatter_policy.py:47` and `:287-316`, and the `_body_sha256` helper is at line 306.
- `test_severity_floor_unweakened` finds its block by the header, so inserting a line at line 84 is safe.
- The cap-regression and sweep scans in `test_review_severity_rule.py` work line by line, not per file. Copying the Fix Cycles line into the three agents does not trip them.

**Plan gate rules:**
- No checkbox or numbered lines.
- Tasks 1 to 5 are numbered without gaps, and each phase has one task.
- 5 phases, inside the 4 to 8 allowed for depth standard.
- No task depends on a later one: Task 4 depends on Task 3, and Task 5 on Task 4.

[provenance: V2 sound section, minus the withdrawn search claim]

## Not checked

- Whether the generator, run with v6.1.0, lists anything beyond the removed agents (the plan stops and reports if it does).
- Whether `.dev/review-severity-rule/cap-edits.yaml` is tracked by git.
- The keep or refactor rows for all 54 agents (Task 1 runs the search and follows its result).

[provenance: V2]
