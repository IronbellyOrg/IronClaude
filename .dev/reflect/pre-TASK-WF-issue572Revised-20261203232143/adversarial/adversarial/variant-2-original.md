persona: qa
model_class: opus
model: opus (alias ANTHROPIC_DEFAULT_OPUS_MODEL = claude-gw-tier1a[1m])
note_orchestrator: reply saved as returned; only change: the absolute worktree prefix is shortened to repo-relative paths, PKG = .dev/tasks/to-do/TASK-WF-issue572Revised-20261203-231740, PLAN = PKG/TASK-WF-issue572Revised-20261203-231740.md

# Reviewer 2 card: qa lens, UC-1 pre-execution, second review

**Spec:** PKG/source.md (read in full, lines 1-75)
**Plan:** PLAN (read in full, lines 1-137)
**Verdict:** FAIL. One blocking finding (R2-01). The rest are Medium or Note.

## Findings

### R2-01: one Task 5 test still uses the fixture the plan deletes
- **class:** Drift
- **grade:** Blocking (Missing)
- **claim:** Task 5 deletes the pytest fixture `rf_team_lead_text` and only rewrites the byte-stability tests at lines 376, 396 and 403. A fourth test, `TestPathAExecutionLogHaltBinding.test_fix_cycles_line_contains_halt_verb` (lines 638-651), also asks for `rf_team_lead_text`. The plan never mentions it, and it also says to keep every Path A test "unchanged in meaning".
  - What breaks: once the fixture is gone, that test errors with "fixture not found". So the plan's own Task 5 checks fail as written: `uv run pytest tests/audit/test_dnsp_all_agents_fail_bypass.py -q` (plan line 132) and the full pytest run (plan line 133).
  - The missing step: rewrite that test to loop over the three wrapper files, like the other three.
  - The spec's own facts list (source.md:68) only counts "byte-stability tests at lines 376 to 410", so the gap goes back to the spec. The plan still has to cover it.
- **location:** plan lines 121, 132, 133
- **citations:** tests/audit/test_dnsp_all_agents_fail_bypass.py:261-263; tests/audit/test_dnsp_all_agents_fail_bypass.py:368-410; tests/audit/test_dnsp_all_agents_fail_bypass.py:638-651; PKG/source.md:68
- **tag:** Grounded

### R2-02: one pull request per phase is still only a Constraint
- **class:** Drift
- **grade:** Medium
- **claim:** This is spec defect F-08 and requirement REQ-002 (also INF-003 in the coverage matrix). The worktree, `/sc:pr-submit` and merge-order rule appears only in Constraints (plan line 20). No task body has a step to create the worktree, open the pull request, or wait for the previous merge. No acceptance check covers it either. The first review's F-08 complaint was exactly "No step creates a worktree or opens a PR per removal". A plan reader still gets the rule, so it is not missing in substance. The Task 1 and 2 diff checks partly enforce it; the Task 4 and 5 checks do not.
- **location:** plan lines 20, 60-137
- **citations:** PKG/source.md:36; PKG/source.md:59; .dev/reflect/pre-TASK-WF-issueSummary-20261203223150/REPORT.md:35; .dev/reflect/pre-TASK-WF-issueSummary-20261203223150/REPORT.md:80
- **tag:** Grounded

### R2-03: the coverage matrix leaves out three spec rules
- **class:** Drift
- **grade:** Medium
- **claim:** The matrix only maps REQ-001 to REQ-011 and INF-001 to INF-006. Three spec lines that require something of the new plan are not mapped:
  - F-07: delete a stale `.claude/agents/<name>.md` copy and never stage it.
  - F-08: one pull request per phase.
  - F-09: record implement-retry-adviser and pm-agent as `refactor`.

  F-09 is handled in Task 1's body (plan line 36). F-07 lives only in Constraints (plan line 21). The `make sync-dev` / `make verify-sync` steps in Tasks 2 to 5 do not repeat it. Both commands are real Makefile targets, as the project instructions confirm. A fresh worktree has no stale copy, so the checks can still pass.
- **location:** plan lines 21, 36, 74, 100, 128
- **citations:** PKG/source.md:58-60
- **tag:** Grounded

### R2-04: Task 1's "finds it once" check misfires on names inside other names
- **class:** Drift
- **grade:** Medium
- **claim:** The check is "a loop that greps the page for each name finds it once as a row". Some agent names sit inside longer ones: `rf-qa` inside `rf-qa-qualitative`, and `deep-research` inside `deep-research-agent`. A whole-word grep also matches across a hyphen. The "other mentions" column will also name other agents. So a plain grep loop reports more than one hit on a correct page. The check needs to match the first table cell exactly. The plan's wording "as a row" hints at this but does not say how to check it.
- **location:** plan line 41
- **citations:** tests/unit/test_cli_install.py:55-66
- **tag:** Grounded

### R2-05: Task 2's replacement sentence drops the line's label
- **class:** Note
- **grade:** Note
- **claim:** The real line 308 is `**When:** After task file creation (A.8 in tech-research), ...`. The replacement text the plan quotes leaves out the `**When:** ` prefix. Swapping the whole line as written would remove the label. Only the parenthesis should change.
- **location:** plan line 52
- **citations:** src/superclaude/agents/rf-qa.md:306-309
- **tag:** Grounded

### R2-06: the changelog heading says "three" before three are removed
- **class:** Note
- **grade:** Note
- **claim:** Task 3 adds `### Breaking: three rf-* agents removed` while only rf-task-executor is gone. The heading is wrong if Task 4 or Task 5 never merges.
- **location:** plan line 72
- **citations:** CHANGELOG.md:5; CHANGELOG.md:63
- **tag:** Grounded

### R2-07: Task 1's diff check can miss the new page
- **class:** Note
- **grade:** Note
- **claim:** `git diff --name-only origin/integration` does not list untracked files. The new page shows up only after it is added or committed, and the criterion does not say when to run the check.
- **location:** plan lines 44, 57
- **citations:** none (this is how git behaves, not something in the repo)
- **tag:** [INFERRED]

## What I checked and found sound

**Blocking findings F-01 to F-06 from the first review are fixed in task bodies and acceptance checks, not only in Constraints:**
- **F-01 and F-06 (search scope):** I counted name hits per file across `src`, `tests` and `plugins`. Each removal task's search, with its exclusions, can find nothing after that task's edits.
  - rf-task-executor: rf-assembler line 47, rf-task-researcher lines 40 and 59, and agent_template_worker.
  - rf-task-builder: rf-task-researcher lines 3, 35, 39, 49, 50 and 58, plus four templates.
  - rf-team-lead: rf-assembler lines 48, 57, 58 and 64, rf-task-researcher lines 41, 51 and 57, the five templates, and the three wrapper agents.
  - The "template 02" search only hits rf-task-builder and rf-team-lead. The Fix Cycles line (`rf-team-lead.md:464`) names no agent.
- **F-02 (review-severity fixture):** rows C-012 to C-016 and C-017, and `handled_elsewhere` lines 498, 500, 512, 513 and 514, match the plan. The row count pin is at line 285. `.dev/review-severity-rule/cap-edits.yaml` exists. Other rows still carry the at-cap clause, so `test_d` keeps passing.
- **F-03 (hidden-input guard test):** the constant (lines 62-64), the existence test (lines 129-130) and the builder class (line 138) match the plan.
- **F-04 (retire data timing):** the generator has `--tag` and `--check`. The test file has the expected-names tuple at line 170, the comment at lines 135-136, and the generator-output comparison at lines 127-132.
- **F-05 (Task 1 search):** the callers search leaves out tests. Eval suites are covered through `src/superclaude/cli`.

**F-09, F-10 and F-11:**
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

**Not checked:**
- Whether the generator, run with v6.1.0, lists anything beyond the removed agents (the plan stops and reports if it does).
- Whether `.dev/review-severity-rule/cap-edits.yaml` is tracked by git.
- The keep or refactor rows for all 54 agents (Task 1 runs the search and follows its result).

confidence: 0.82
reviewer_model_self_report: claude-gw-tier1a (a Claude model; the exact model id is not shown to me)
