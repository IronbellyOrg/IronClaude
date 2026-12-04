# Reflect report (pre-execution): TASK-WF-issueSummary-20261201-203616

- Mode: pre (UC-1). Tier reached: 1 (single-agent pass run inline by the orchestrator).
- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/source.md` (sha256 e998440e...24e2b)
- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/TASK-WF-issueSummary-20261201-203616.md` (sha256 07cc3ec8...9ed)
- Status: partial. Reason: no heterogeneous reviewers, no separate calibrator agent and no separate evidence-validator agent were spawned (inline fallback, `calibration: inline-fallback`, `evidence_validator_ran: false`). Requirement extraction (Pass 1 and 2) was done by hand, not by the deterministic parser in `refs/coverage-mapping.md`.
- Grounding: Grep, Glob, Read floor only. Codegraph index was fresh but the change is Markdown, prose pins and tests, so no graph row is cited.
- Verdict: PASS with notes. Blocking findings: 0.

## Coverage matrix (spec requirement to plan task)

| Requirement (source section) | Task | Result |
|---|---|---|
| D1-a Lite in the two stubs, Standard and Full as new files (1) | 5, 6, 7 | covered |
| D2 tier by complexity, rule 10 and shipped tier text (1, 4) | 8, 9 | covered |
| D3-b neutral markers, no `<!-- sc:issue:` text (1) | 5, 6, 7 (tests) | covered |
| D4 repo-name ban test (1) | 5, 6, 7, 8 (tests) | covered |
| D5-a cards in the first comment, heading kept (1) | 7 | covered |
| Judge's list applied to the new family (2) | 5, 6, 7 | covered |
| Four `/sc:issue` templates from comments 6 to 9, plan block identical (2) | 2, 3, 4 | covered |
| Five bug gaps (3) | 3, 4 | covered |
| Tier table, no scoring script (4) | 8 | covered |
| Priority, Fix approach, Test plan wording, `create.md:82` untouched (5) | 1, Constraints | covered |
| Two unknown phrases kept (5) | Constraints | covered |
| Growth fallback, no owner-go wait in rule 10, 20,000-character guide (6) | 2, 9, 7 | covered |
| Boundaries (7) | Constraints | covered |
| Done when: baseline test run first | 1 | covered |
| Done when: stubs, new files, installer set, markers | 5, 6, 7, 8 | covered |
| Done when: rule 10 and its three lockstep copies | 9 | covered |
| Done when: five test files plus new tests | 1 to 9 | covered |
| Done when: `make sync-dev` and `make verify-sync` | 11 | covered |
| Done when: blind fill of Lite, Standard, bug and feature drafts | 2, 3, 5, 6 | covered (see N3) |
| Done when: staged-file list (`git diff --cached`) and the pull request through `/sc:pr-submit --monitor 3` | none | see M1 |

Pass 2 (inferred requirements): none beyond the table; `coverage_degraded` not set.

## Findings

### M1 (Medium): the last two Done-when items have no task

Evidence: `source.md` section 8, last two checkboxes (`git diff --cached --name-only` and the pull request). The plan's Task 11 checks `git status --short` instead and no task or constraint says who opens the pull request. Consequence if corrected: a line in Constraints saying the session running the plan commits, pushes and opens the pull request through `/sc:pr-submit --monitor 3` after Task 11 (the launch prompt already says so), so the requirement is not silently dropped. No decision rests on it, so it is not blocking.

### M2 (Medium): Tasks 2 and 3 leave `tests/skills/test_issue_protocol.py` red until Task 4

Evidence: `tests/skills/test_issue_protocol.py:48-73` hard-codes the bug heading lists and the analysis (`analysis/analyze-sc-issue-protocol.md` section 4, step 2) says the templates, the create.md bullets, the test file and the design table "pin each other" and belong in one commit. A per-task reviewer who runs the suite after Task 2 or 3 sees failures that Task 4 fixes. Consequence if corrected: either merge Tasks 2 to 4 or state in Tasks 2 and 3 that the suite is expected red until Task 4. Not blocking: the order is still executable and Task 4 depends on both.

### N1 (Note): Task 1, third acceptance bullet is muddled

It says the suite "still passes" and then that a failure is expected. Rewrite as: `tests/skills/test_issue_worker_agents.py` passes; `tests/skills/test_issue_protocol.py` passes unless a heading list is affected.

### N2 (Note): Task 9 wording hazard in rule 10

`tests/cli/test_issue_body_templates.py:70-75` requires `rule.index(handoff) < rule.index("handed") < rule.index(backlog) < rule.index("parked")`. The new rule text must not use the word "handed" before the `~/.claude/ISSUE-HANDOFF.md` path. Add to Task 9.

### N3 (Note): the quick-depth `/sc:issue --create` checks are simulated

Tasks 2 and 3 use a fresh subagent filling the template into `./artifacts/`, not the real `--create` command (which would post to GitHub). That is the right call under the launch rules; say so in the ledger.

## Grounded checks (re-Read this run)

- `src/superclaude/cli/install_core.py:15-30` holds `KNOWN_CORE_FILES` with 12 names; the test at `tests/cli/test_how_we_work_install.py:44-45` pins it to the shipped set. Task 6, 7 and 8 each add their name.
- `src/superclaude/core/CLAUDE.md:43` is the one rule 10 line; `tests/cli/test_issue_body_templates.py:57-75` pins it as described in Task 9.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md:20` and `src/superclaude/commands/issue.md:21` carry the "rule 10 itself is unchanged" sentence; `tests/commands/test_issue_command.py:15-20` pins it.
- `scripts/issue_criteria.py:288` defines `extract_items`.
- No plugin copy of rule 10 exists (Grep found it only under `src/` and `tests/`).
- Lite code block (issue 921 comment 4) has four `##` headings in the order the stub pin expects, each with text below it.

## Counts

finding_counts: blocking 0, label_high 0, medium 2, note 3.
