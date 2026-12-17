```yaml
contract_version: 1.9.0
status: partial                       # forced: the evidence validator dropped 2 citations
mode: pre
tier_reached: 2
confidence_calibrated: 0.77           # mean of the two reviewer cards' blind-calibrated scores (0.74, 0.79); the merged card was not itself re-calibrated
citations_total: 71
citations_revalidated: 69
citations_dropped: 2
citations_inferred: 1
citation_budget_policy: full_reread   # the validator re-read all 68 file-and-line citations although there are more than 20
coverage_degraded: parsed-sparse
```

# Reflect report (pre-execution): plan TASK-WF-issueSummary-20261203-221804 against its source

- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/TASK-WF-issueSummary-20261203-221804.md` (7 tasks, 4 phases)
- Source: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/source.md` (issue 572 summary)
- **Verdict: FAIL.** 6 blocking findings, 5 Medium, 6 Notes. Details of the merged review: `adversarial/merged-card.md`.

## What this means

The plan covers what the source asks for, but five of its seven tasks carry acceptance checks that cannot pass as written, or leave a dependent test broken. Applying the findings to a copy of the plan (workflow's remediation step) is the next action; the plan as it stands should not be executed.

## Tier decision

Tier 2. The source has no requirement ids, so the parse-density guard (`coverage_degraded: parsed-sparse`) forbids a Tier 1 stop. Calibrated confidence of the Tier 1 card was 0.58 (below 0.85). Two reviewers (haiku and opus class; sonnet excluded because the plan author is sonnet class) wrote cards, which were debated through `sc-adversarial-protocol` (2 rounds, depth standard). Debate agreement 0.85; convergence is blocked by two HIGH unaddressed invariants (INV-006, INV-011), both carried into the merged card as findings F-01 and F-06. Details: `artifacts/tier_decision.yaml`, `adversarial/adversarial/debate-transcript.md`, `adversarial/adversarial/invariant-probe.md`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | "Record one disposition (keep, refactor, simplify or remove) for every agent file, with its reason and the command or skill that uses it" | source.md:11 | Task 1 (containment 0.83) |
| INF-002 | "found by a search that includes skill `refs/` folders" | source.md:11 | Task 1 (0.83) |
| INF-003 | "Each removal goes through its own pull request and worktree off `integration`" | source.md:11 | none (0.56); covered only by a Constraint, see F-08 |
| INF-004 | "is listed as a breaking change in the release notes" | source.md:11 | Task 6 (0.60) |
| INF-005 | "is also removed from existing installs by the retire step" | source.md:11 | matcher chose Task 6 (0.80); the plan's retire task is Task 7 (see N-04) |
| INF-006 | "`plugins/superclaude/agents/` \| Mirror that must match" | source.md:18 | matcher chose Task 4 (0.80); the plan covers it by a Constraint (the mirror holds no rf-* file) |

Parsed requirements: 0. `coverage_pct: null`; `coverage_pct_union: 0.8333`; `unmapped_requirements_union: [INF-003]`. All six quotes were re-read against `source.md` by the orchestrator and match; none was dropped.

## Blocking findings

### Deviation F-01: Tasks 3 and 4 acceptance greps cannot pass in the stated order (Drift)
- **Location:** PLAN:62-67, 73-78, 82-86
- **Evidence:** the three agents name each other (rf-task-executor names rf-task-builder 4 times and rf-team-lead 8; rf-task-builder names the executor 2 and the team lead 7; rf-team-lead names the executor 6 and the builder 7; counts by `grep -c -w`, re-checked by the validator); `src/superclaude/agents/rf-team-lead.md:351, 418, 462` still match Task 4's `template 02` grep until Task 5; `rf-task-builder.md:3, 40` name the executor.
- **Rationale:** a plan check that cannot pass in any removal order. Sources: reviewer findings R1, R2-04, INV-006, INV-012.
- **Default remediation:** scope each task's grep to exclude the agent files still pending removal, or remove the three in one PR.

### Deviation F-02: review-severity fixture rows break `tests/skills` (Drift)
- **Location:** `tests/skills/fixtures/review_severity_cap_edits.yaml:110-158`; `tests/skills/test_review_severity_rule.py:59-61, 255-305`
- **Evidence:** rows C-012 to C-017 name the builder and executor files; the test reads each row's file; the row count is pinned at 58; a byte-for-byte copy sits at `.dev/review-severity-rule/cap-edits.yaml`; PLAN:86 only says "check".
- **Default remediation:** add the row removals (and the copy and the 58 pin) to Tasks 3 and 4.

### Deviation F-03: `tests/audit/test_hidden_input_guard.py` needs the builder file (Drift)
- **Location:** `tests/audit/test_hidden_input_guard.py:62-64, 129-160, 195, 207-214`; PLAN:75-79
- **Evidence:** two tests read `rf-task-builder.md`; five audit fixture files name it (`tests/audit/fixtures/execution_context/` and `tests/audit/fixtures/hidden_input_guard/`); `header_empty_done.md` and `header_populated_done.md` must keep an identical Execution Context hash.
- **Default remediation:** state in Task 4 what replaces the NFR-CONV.3 rule check and how the five fixtures change.

### Deviation F-04: retire data comes too late (Drift)
- **Location:** PLAN:21, 68, 79, 90, 105-109; `tests/cli/test_install_retired_files.py:127-136, 170-181`; `scripts/gen_retired_install_data.py:110-129`
- **Evidence:** the equality test regenerates the data from the working tree, and the test file says each removal PR adds its names; Tasks 3 to 5 do not run `tests/cli`. The failure needs tag v5.0.0 present (the test is skipped without it): the CI effect is [INFERRED] from the local test.
- **Default remediation:** move the regeneration into each removal task and add `tests/cli` to their checks.

### Deviation F-05: Task 1's acceptance check cannot pass (Drift)
- **Location:** PLAN:30, 38, 42; `tests/unit/test_cli_install.py:57, 60, 63-64`
- **Evidence:** every `remove` row must show `none found` from a search that includes `tests`, but every agent marked remove is named in the installer test list.
- **Default remediation:** search only commands, skills, hooks and eval suites for the caller test, or allow test names.

### Deviation F-06: retire data names break the plan's own name greps (Drift)
- **Location:** `src/superclaude/cli/install_retired_data.py:31`; `tests/cli/test_install_retired_files.py:170`; PLAN:67, 78
- **Evidence:** once F-04 is fixed, the regenerated data and the expected list carry the removed names as keys, so each task's `git grep -w <agent> -- src tests plugins` matches them.
- **Default remediation:** exclude those two files in the greps.

## Medium findings and Notes

| id | grade | claim | citations |
|----|-------|-------|-----------|
| F-07 | Medium | `make sync-dev` only copies, so a stale `.claude/agents/<name>.md` from an earlier sync makes `make verify-sync` fail (only in a reused checkout; this worktree has none) | Makefile:126-130, 218-226; PLAN:22, 64, 75, 86 |
| F-08 | Medium | No step creates a worktree or opens a PR per removal or waits for the previous merge; Tasks 1 and 2 belong to no PR | source.md:11; PLAN:21, 64, 75, 86 |
| F-09 | Medium | Task 1's rule says `refactor` for a kept agent with a known defect, but expected rows mark implement-retry-adviser (issue 393) and pm-agent (issue 536) `keep`; PLAN:32 "confirm each" resolves it for the rule | PLAN:30, 32, 34; source.md:23 |
| F-10 | Medium | The retire step removes only copies whose bytes match a release-tag hash; the three agent files changed after v6.1.0 (commits 345cd3880 and 125e03473, confirmed by the orchestrator with `git log v6.1.0..HEAD`), so a copy installed from `integration` or `master` is kept | scripts/gen_retired_install_data.py:8-9, 119-129; PLAN:15, 109-112 |
| F-11 | Medium | Task 5 paraphrases the rf-team-lead Fix Cycles rule, but the test pins its exact bytes by sha256 in the three wrapper agent files; the plan should require the fixture line verbatim | tests/audit/test_dnsp_all_agents_fail_bypass.py:61, 74, 233-248, 329-337, 396-410; tests/audit/fixtures/rf-team-lead-fix-cycles-rule.txt; PLAN:86 |
| N-01 | Note | Constraints say deleting a removed agent's own pin needs no owner yes; the test file attaches the gate to the whole table | PLAN:23; tests/agents/test_agent_frontmatter_policy.py:1-5, 310-316 |
| N-02 | Note | Task 7's check wording is right, but the constant `_REMOVED_IN_6_1_0_AGENTS` and the comment at :135-136 would name post-6.1.0 removals | PLAN:109-112; tests/cli/test_install_retired_files.py:135-136, 170 |
| N-03 | Note | [INFERRED] Spec route says brainstorm then design; the plan has no design step and cites no agreement for its scope | source.md:7; PLAN:19 |
| N-04 | Note | The coverage matrix maps INF-005 (retire step) to Task 6 although Task 7 is the retire task | reflection-card.yaml:18-19, 40; source.md:11, 18 |
| N-05 | Note | Task 6 writes a changelog entry, not release notes; matches repo practice | PLAN:99-103; CHANGELOG.md:5 |
| N-06 | Note | Task 2 depends on Task 1 but uses nothing from it; rf-task-researcher line references may shift across Tasks 3 to 5 | PLAN:49-51, 64, 75, 86 |

## Evidence-validator result

All 17 findings kept. 2 citations were dropped and removed from the card (`tests/skills/fixtures/review_severity_cap_edits.yaml:495-514` under F-02 does not support the claim; `PLAN:51` under F-07 is Task 2, which deletes nothing). 8 further citations were corrected or added (F-03, F-04, F-05, F-07, F-10, F-11, N-04, N-06). The validator had no shell, so the two commits under F-10 were not checked by it; the orchestrator confirmed them with `git log v6.1.0..HEAD`. A zero-drop result did not occur.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 71` = 0.01

## Recommendations

### Recommendation R-001: Scope the removal tasks' name greps (P0)
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/TASK-WF-issueSummary-20261203-221804.md` (Tasks 3, 4, 5)
- **Change:** exclude the agent files still pending removal, `src/superclaude/cli/install_retired_data.py` and `tests/cli/test_install_retired_files.py` from each task's `git grep`; keep the full-clean grep only in Task 5, and replace the `template 02` grep accordingly.
- **Verifier:** re-run `/sc:reflect --mode pre` on the revised plan; F-01 and F-06 do not reappear.
- **Linked deviation(s):** F-01, F-06
- **Priority:** P0

### Recommendation R-002: Put the dependent test and fixture changes into the removal tasks (P0)
- **File:** same plan (Tasks 3, 4, 5)
- **Change:** name the `review_severity_cap_edits.yaml` row removals and the `.dev/review-severity-rule/cap-edits.yaml` copy and 58 pin, and the `tests/audit/test_hidden_input_guard.py` plus five fixture changes, in the task that deletes the agent.
- **Verifier:** the revised plan's tasks list those files; `uv run pytest tests/skills tests/audit -q` is the task check.
- **Linked deviation(s):** F-02, F-03
- **Priority:** P0

### Recommendation R-003: Move the retire-data step into each removal task (P0)
- **File:** same plan (Tasks 3 to 5, 7)
- **Change:** regenerate `install_retired_data.py` in each removal task, add `tests/cli` to the check, and keep Task 7 for the final tag check; fix Task 1's `none found` rule.
- **Verifier:** `uv run pytest tests/cli/test_install_retired_files.py -q` appears in each removal task's acceptance criteria.
- **Linked deviation(s):** F-04, F-05
- **Priority:** P0

### Recommendation R-004: Close the Medium gaps in one pass (P1)
- **File:** same plan (Constraints, Tasks 1, 5, 7)
- **Change:** add the per-removal worktree and PR steps and the stale `.claude/agents` copy cleanup; resolve the implement-retry-adviser and pm-agent disposition rule; require the Fix Cycles fixture line verbatim in Task 5; say in Task 7 that only tag-matching installs are retired.
- **Verifier:** the revised plan names each of these items.
- **Linked deviation(s):** F-07, F-08, F-09, F-10, F-11
- **Priority:** P1

## Not checked

Whether the generator's regenerated hashes are what the plan expects (not run); how installs reach users (decides how serious F-10 is); whether CI fetches tags. No reviewer ran any test.
