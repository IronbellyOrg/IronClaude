# Reflect pre-execution review (advisory): TASK-WF-slice1OfIssue769-20261203-075657

Mode: pre (UC-1). Tier reached: 1 (single-agent, grounded). Status: partial.

## Why partial

- Parse-density guard (Step 1B.2b): the spec snapshot `./source.md` is one inline sentence with no requirement IDs, so parsed rows = 0 and inferred rows = 3. `coverage_degraded: parsed-sparse` forbids the Tier 1 stop and routes to Tier 2.
- Tier 2 (heterogeneous reviewers plus adversarial merge) was NOT run. No reviewer agents, no blind calibration, no evidence-validator agent, no adversarial merge happened. This report is the Tier 1 pass only, and the orchestrator re-read every cited fact itself (this is not an independent gate).
- `evidence_validator_ran: false`; `coverage_pct` and `coverage_pct_union` not computed.

## Coverage map (Pass 2 inferred rows, quoted from ./source.md)

| Id | Quote | Mapped task | Result |
|---|---|---|---|
| INF-001 | "write tests/agents/test_agent_frontmatter_policy.py" | Task 1, Task 2 | covered |
| INF-002 | "tests/core/test_project_claude_md_absolute_rules.py" | Task 3, Task 4 | covered |
| INF-003 | "as specified in section 8 item 1 of ...769-full-context.md" | Tasks 1 to 4 (content read from the hand-off file in this session) | covered, but see finding 1 |

## Grounded checks (all re-run on branch ironbelly/issue-769-trim at 806810a3a, read-only)

- The 20 agents with `disallowedTools: Artifact, ArtifactComments, ArtifactData` in `src/superclaude/agents/` are exactly the 20 named in Task 1. The plugin mirror holds that line on 18 files (no copy of debate-orchestrator or merge-executor), so Task 1's "skip a missing mirror file" is right.
- `memory: project` is only in rf-task-builder.md and rf-task-researcher.md; `omitClaudeMd: true` is only in audit-comparator.md, audit-validator.md and evidence-validator.md (src only, no plugin copies); each of those three has exactly one `## Repo Rules (IronClaude)` heading.
- `Skill` does not appear in the frontmatter of rf-qa, rf-analyst, rf-qa-qualitative, nor in the `disallowedTools` of debate-orchestrator, merge-executor, quality-engineer.
- CLAUDE.md is 29,163 bytes. The five `## ABSOLUTE RULE:` headings are at lines 9, 16, 35, 39, 80. The worktree subsection cut ends at line 345 (`## 📝 Key Documentation Files`). All nine key phrases in Task 3 exist verbatim in the sections Task 3 assigns them to.
- The regression-gate paths exist (`tests/audit`, `tests/cli/reflect`, `tests/hooks`, `tests/skills`, `tests/unit/test_cli_install.py`), `make verify-sync` exists (Makefile line 166), pyyaml 6.0.4 and ruff 0.17.3 run under `uv run`.
- The five roster tests named in Task 1 exist: tests/agents/test_tavily_tool_parity.py, tests/agents/test_codegraph_rosters.py, tests/agents/test_workflow_reviser_readonly.py, tests/cli/reflect/test_reviewer_readonly_tools.py, tests/skills/test_issue_worker_agents.py.

## Findings

No Blocking finding: no wrong decision, missing deliverable or safety problem was found in the plan.

1. Medium: the specification the plan implements (section 8 item 1 of the hand-off file) is outside the repo and not in `./source.md`; the plan restates it in full, but a reader holding only the package cannot check the restatement. Consequence if fixed: none for the tests; this is a traceability weakness. Follow-up candidate: none needed for this slice.
2. Medium: Task 2 pins the body hash of every agent file (54 files), so any later edit to any agent body fails the test until its pin is refreshed. That is what the hand-off asks for ("pins agent bodies by hash"), and the failure message tells the editor to get the owner's yes. Follow-up candidate: if it proves noisy, narrow the pins to the 3 omitClaudeMd agents and the rf agents in a later slice.
3. Note: the agent count in Task 2 is expressed as "files minus README.md" (54 today), which is correct; an earlier draft figure of 55 is not used.

finding_counts: blocking 0, label_high 0, medium 2, note 1.
