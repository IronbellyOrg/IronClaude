## T1 card excerpt


- 12 inferred requirement rows; 11 map to tasks, 1 (live proof) is excluded by the spec itself. Parsed ids: 0, so coverage is `parsed-sparse`. See `artifacts/coverage-matrix.md`.
- Task 8's second acceptance bullet asks the executor to remove `model: inherit` from one agent file temporarily and then restore it. The check is useful but mutates a delivery file mid-task.
- Task 11 acceptance says exactly 33 changed agent files. This holds only if no mirror test other than the `implement-retry-adviser` byte-equality test forces another plugin copy to change.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T04:11Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-916 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-916 (this review reads Markdown and one test file; use Read/Grep only)

### .dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-041126/source.md:1-1
```text
Issue 916 (IronbellyOrg/IronClaude): give every agent file in src/superclaude/agents/ an explicit model outcome. SCOPE FOR THIS RUN (owner decisions D3, D6, D7, D10, D13 on issue 915, and the owner answer of 2026-11-28 on issue 916 that the 12 sonnet agents wait for issue 932): (1) add `model: inherit` as an explicit frontmatter line to the 32 agent files that have no `model:` line today (all agent files except README.md, the 12 `model: sonnet` agents, the 2 `model: opus` owner exceptions auggie-reviewer and eval-suite-author, and the 3 issue-worker pins); (2) add a completeness test to tests/skills/test_model_alias_policy.py that lists every src/superclaude/agents/*.md except README.md and fails any file with no explicit `model:` line, so 49 agents each state one outcome; (3) do NOT change the 12 `model: sonnet` agents to claude-gw-tier1b in this run, because issue 932 (role tier limits must not apply to agent-file models) is still open and the owner said the 12-agent move waits for it; record this as a blocker in .dev/issues/916/blocker.md; do not touch the 2 opus agents, sc-bare-review, the 3 issue-worker pins, skills' per-call aliases, or any effort: line; (4) leave the plugin copies in plugins/superclaude/agents/ unchanged unless a mirror check fails (open question 2 of the issue is undecided), and run make sync-dev, make verify-sync, make lint and uv run pytest tests/skills/test_model_alias_policy.py; (5) before editing, check that no caller passes a per-call model: that defeats the new inherit line (caller-override inventory) and record it. Also update docs/reference/model-aliases.md only if it states how agents without a model line behave. No undated native ids (claude-sonnet-5-5) anywhere. Stage nothing under .claude/ except settings.json. Live proof is a later step by the agent, outside the plan: fresh session through the gateway calling two changed agents with no model argument, proxy log lines saved under .dev/issues/916/. --depth quick --handoff none
```

### .dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-041126/TASK-WF-issue916Ironbell-20261201-041126.md:1-137
```markdown
     1	---
     2	schema: workflow-plan/1.2
     3	source: ./source.md
     4	strategy: systematic
     5	depth: quick
     6	slug: TASK-WF-issue916Ironbell-20261201-041126
     7	version: "1"
     8	priority: Medium
     9	created_date: "2026-12-01"
    10	---
    11	
    12	# Give the 32 agents with no model line an explicit `model: inherit` (issue 916, unblocked part)
    13	
    14	Source: ./source.md
    15	Goal: Every agent file in `src/superclaude/agents/` except `README.md` states one explicit `model:` outcome, a test enforces it, and the held move of the 12 `sonnet` agents to `claude-gw-tier1b` is recorded as a blocker on issue 932.
    16	
    17	## Constraints
    18	
    19	- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
    20	- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
    21	- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
    22	- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
    23	
    24	## Phase 1: Record the caller check, then add the explicit lines
    25	
    26	## Task 1: Write the caller-override inventory
    27	
    28	Create `.dev/issues/916/caller-override-inventory.md`. It states, from `./artifacts/codegraph-grounding.md` (section `## Dependents`) and a fresh Grep of `src/superclaude/skills` and `src/superclaude/commands`, which callers pass a per-call `model` and whether any of them names one of the 32 agents. It must list `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` (dispatch of `merge-executor` with the text `opus or sonnet (highest available)`, the decision D12 exception, not edited), `src/superclaude/skills/sc-recommend/SKILL.md` (unnamed classifier subagent with `model: haiku`), and `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` with `src/superclaude/commands/auggie-review.md` (`--revagent`, which concerns `auggie-reviewer`, an `opus` exception). It also states the residual risk that `CLAUDE_CODE_SUBAGENT_MODEL` and its force form cannot be inventoried from the repository.
    29	
    30	Acceptance criteria:
    31	- `.dev/issues/916/caller-override-inventory.md` exists and names each of the three callers above with its file path and line.
    32	- The file states that only `merge-executor` among the 32 has a caller that can override the new `inherit` line, and states the residual environment-variable risk.
    33	
    34	## Task 2: Add `model: inherit` to the 9 engineering persona agents
    35	
    36	Depends on: Task 1
    37	
    38	In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line: `backend-architect.md`, `devops-architect.md`, `frontend-architect.md`, `performance-engineer.md`, `python-expert.md`, `quality-engineer.md`, `refactoring-expert.md`, `security-engineer.md`, `system-architect.md`.
    39	
    40	Acceptance criteria:
    41	- Each of the 9 files has exactly one `model:` line in its frontmatter and its value is `inherit`; no other line of any of them changed (`git diff --stat` shows one added line per file).
    42	- `uv run pytest tests/skills/test_model_alias_policy.py -q` still passes, because `inherit` is an allowed value.
    43	
    44	## Task 3: Add `model: inherit` to the 7 analysis and teaching agents
    45	
    46	Depends on: Task 1
    47	
    48	In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line: `business-panel-experts.md`, `learning-guide.md`, `requirements-analyst.md`, `root-cause-analyst.md`, `self-review.md`, `socratic-mentor.md`, `technical-writer.md`.
    49	
    50	Acceptance criteria:
    51	- Each of the 7 files has exactly one `model:` line in its frontmatter and its value is `inherit`; `git diff --stat` shows one added line per file.
    52	
    53	## Task 4: Add `model: inherit` to the 4 orchestration agents
    54	
    55	Depends on: Task 1
    56	
    57	In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line: `debate-orchestrator.md`, `merge-executor.md`, `pm-agent.md`, `repo-index.md`. `merge-executor.md` is dispatched by `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` with its own per-call model text (recorded in Task 1); that skill is not edited.
    58	
    59	Acceptance criteria:
    60	- Each of the 4 files has exactly one `model:` line in its frontmatter and its value is `inherit`; `git diff --stat` shows one added line per file.
    61	- `uv run pytest tests/commands/test_help_text_fixes.py tests/skills/test_review_severity_rule.py -q` passes, which covers the `pm-agent.md` text checks.
    62	
    63	## Task 5: Add `model: inherit` to the 4 tool-restricted agents
    64	
    65	Depends on: Task 1
    66	
    67	In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line, after the existing `tools:`, `effort:` and `permissionMode:` lines, which stay unchanged: `implement-retry-adviser.md` (keeps `effort: high`), `troubleshoot-analyst.md` (keeps `permissionMode: plan`), `deep-research.md`, `deep-research-agent.md`.
    68	
    69	Acceptance criteria:
    70	- Each of the 4 files has exactly one `model:` line with the value `inherit`, and its `tools:` line and, where present, its `effort:` and `permissionMode:` lines are byte-identical to before.
    71	- `git diff` of `implement-retry-adviser.md` shows only the added `model: inherit` line.
    72	
    73	## Task 6: Add `model: inherit` to the 8 `rf-*` agents
    74	
    75	Depends on: Task 1
    76	
    77	In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line, after the existing `permissionMode: bypassPermissions` and `tools:` lines, which stay unchanged: `rf-analyst.md`, `rf-assembler.md`, `rf-qa-qualitative.md`, `rf-qa.md`, `rf-task-builder.md`, `rf-task-executor.md`, `rf-task-researcher.md`, `rf-team-lead.md`.
    78	
    79	Acceptance criteria:
    80	- Each of the 8 files has exactly one `model:` line with the value `inherit`, and its `tools:` and `permissionMode:` lines are byte-identical to before.
    81	- `grep -L '^model:' src/superclaude/agents/*.md` lists only `src/superclaude/agents/README.md`.
    82	
    83	## Task 7: Mirror the line into the plugin copy of `implement-retry-adviser`
    84	
    85	Depends on: Task 5
    86	
    87	`tests/skills/test_task_workspace_lifecycle.py` (`test_adviser_is_bundled_with_the_plugin_and_selected_by_available_type`, line 919) requires `plugins/superclaude/agents/implement-retry-adviser.md` to be byte-identical to `src/superclaude/agents/implement-retry-adviser.md`. Make the plugin copy equal to the edited source file. The other plugin agent copies stay unchanged (open question 2 of the issue is undecided); `plugins/superclaude/agents/workflow-reviser.md` stays equal to its source, which is not edited.
    88	
    89	Acceptance criteria:
    90	- `cmp src/superclaude/agents/implement-retry-adviser.md plugins/superclaude/agents/implement-retry-adviser.md` prints nothing.
    91	- `uv run pytest tests/skills/test_task_workspace_lifecycle.py tests/agents/test_workflow_reviser_readonly.py -q` passes.
    92	
    93	## Phase 2: Enforce it and keep the docs true
    94	
    95	## Task 8: Add the completeness test
    96	
    97	Depends on: Task 6
    98	
    99	In `tests/skills/test_model_alias_policy.py` add `test_every_agent_has_an_explicit_model_outcome`, placed beside `test_frontmatter_model_is_an_alias_when_present`. It lists every `src/superclaude/agents/*.md` except `README.md`, reads each with `_frontmatter_model`, and asserts the list of files whose model is `None` is empty, with a failure message naming each file. Add a one-line comment saying the owner decision D3 (issue 915) requires one explicit outcome per agent. Do not hard-code a count of 49.
   100	
   101	Acceptance criteria:
   102	- `uv run pytest tests/skills/test_model_alias_policy.py -v` passes, and the new test is in the output as passed.
   103	- With `model: inherit` temporarily removed from one agent file the new test fails and names that file; the file is restored before the task ends (`git diff` shows the line present).
   104	- `make lint` passes for the changed test file.
   105	
   106	## Task 9: Update the model-aliases reference page
   107	
   108	Depends on: Task 6
   109	
   110	In `docs/reference/model-aliases.md` replace the sentence at line 33 ("A missing model field is still skipped; issue #916 owns migration, not this documentation change.") so that it says: skills and commands may still omit `model:`; every agent file except `README.md` now states one explicit `model:` value, `inherit` for the 32 that previously had none, and `tests/skills/test_model_alias_policy.py` (`test_every_agent_has_an_explicit_model_outcome`) enforces it; the 12 `sonnet` agents keep `sonnet` until issue 932 is done. Read the surrounding paragraph and line 17 first and change only text that this edit makes false.
   111	
   112	Acceptance criteria:
   113	- `docs/reference/model-aliases.md` no longer says issue 916 "owns migration" and names the completeness test by its function name.
   114	- The file contains no undated native model id that it did not already contain (`git diff` shows none added).
   115	
   116	## Phase 3: Record the held part and prove the whole change
   117	
   118	## Task 10: Write the blocker for the 12-agent move
   119	
   120	Depends on: Task 9
   121	
   122	Create `.dev/issues/916/blocker.md` stating: the 12 agents `audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser` (plus the mirror `plugins/superclaude/agents/workflow-reviser.md`) still say `model: sonnet`; the move to `model: claude-gw-tier1b` waits for issue 932, because a Member role gets HTTP 400 for tier 1b and the owner answered on 2026-11-28 that role limits must not apply to models named in agents; issue 932 was open on 2026-12-01 and needs owner policy decisions; when it is done, the move needs the `test_cleanup_audit_docs_match_the_audit_scanner_pin` change in `tests/skills/test_model_alias_policy.py` in the same batch as `audit-scanner`, and the plugin mirror of `workflow-reviser`.
   123	
   124	Acceptance criteria:
   125	- `.dev/issues/916/blocker.md` exists, names issue 932 with its open state and date, and lists all 12 agents.
   126	- `grep -l '^model: sonnet' src/superclaude/agents/*.md` lists exactly the 12 files named above and no other.
   127	
   128	## Task 11: Sync and run the local gates
   129	
   130	Depends on: Task 10
   131	
   132	Run `make sync-dev`, then `make verify-sync`, `make lint`, and `uv run pytest tests/skills/test_model_alias_policy.py tests/skills tests/agents tests/commands -q`. Stage `.dev/tasks` and the changed `src/`, `plugins/`, `tests/` and `docs/` files plus `.dev/issues/916/`; stage nothing under `.claude/`.
   133	
   134	Acceptance criteria:
   135	- `make verify-sync` and `make lint` exit 0, and the pytest run reports zero failures.
   136	- `git diff --cached --name-only` lists no path starting with `.claude/` other than `.claude/settings.json`.
   137	- The changed agent files are exactly the 32 files of Tasks 2 to 6 under `src/superclaude/agents/` plus `plugins/superclaude/agents/implement-retry-adviser.md`, 33 in all.
```

### .dev/reflect/pre-issue916Ironbell-20261201041318/artifacts/coverage-matrix.md:1-28
```markdown
     1	# Coverage matrix (UC-1, Step 1B.0)
     2	
     3	Pass 1 (regex `R-|REQ-|SPEC-|T-` ids): 0 parsed ids in source.md. parsed_count = 0.
     4	Pass 2 (inference): 12 inferred rows. inferred_count (12) > parsed_count (0), so `coverage_degraded: parsed-sparse` and the Tier-1 stop is forbidden (Step 1B.2b); route to Tier 2.
     5	Matching note: the deterministic content-word containment script was not run (no CLI call made); the mapping below is a manual orchestrator mapping, recorded as `degraded_components: coverage-mapping:manual`.
     6	
     7	Spec = `.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-041126/source.md` (one physical line, so every citation is `source.md:1`). Plan = `TASK-WF-issue916Ironbell-20261201-041126.md`.
     8	
     9	| id | source | quote (verbatim, spec) | citation | mapped task / section | result |
    10	|---|---|---|---|---|---|
    11	| INF-001 | inferred | "add `model: inherit` as an explicit frontmatter line to the 32 agent files that have no `model:` line today" | source.md:1 | Tasks 2, 3, 4, 5, 6 | covered |
    12	| INF-002 | inferred | "add a completeness test to tests/skills/test_model_alias_policy.py that lists every src/superclaude/agents/*.md except README.md and fails any file with no explicit `model:` line" | source.md:1 | Task 8 | covered |
    13	| INF-003 | inferred | "do NOT change the 12 `model: sonnet` agents to claude-gw-tier1b in this run" | source.md:1 | Constraints bullets 1 and 4; Task 10 acceptance | covered |
    14	| INF-004 | inferred | "record this as a blocker in .dev/issues/916/blocker.md" | source.md:1 | Task 10 | covered |
    15	| INF-005 | inferred | "do not touch the 2 opus agents, sc-bare-review, the 3 issue-worker pins, skills' per-call aliases, or any effort: line" | source.md:1 | Constraints bullet 1; Task 5 acceptance (effort lines unchanged) | covered |
    16	| INF-006 | inferred | "leave the plugin copies in plugins/superclaude/agents/ unchanged unless a mirror check fails" | source.md:1 | Task 7; Constraints bullet 3 | covered |
    17	| INF-007 | inferred | "run make sync-dev, make verify-sync, make lint and uv run pytest tests/skills/test_model_alias_policy.py" | source.md:1 | Task 11 | covered |
    18	| INF-008 | inferred | "check that no caller passes a per-call model: that defeats the new inherit line (caller-override inventory) and record it" | source.md:1 | Task 1 | covered |
    19	| INF-009 | inferred | "update docs/reference/model-aliases.md only if it states how agents without a model line behave" | source.md:1 | Task 9 | covered |
    20	| INF-010 | inferred | "No undated native ids (claude-sonnet-5-5) anywhere" | source.md:1 | Constraints bullet 2; Task 9 acceptance | covered |
    21	| INF-011 | inferred | "Stage nothing under .claude/ except settings.json" | source.md:1 | Constraints bullet 3; Task 11 acceptance | covered |
    22	| INF-012 | inferred | "Live proof is a later step by the agent, outside the plan" | source.md:1 | none, excluded by the spec itself | excluded-by-spec |
    23	
    24	coverage_pct (parsed-only): null (0 parsed rows)
    25	coverage_pct_union: 11/11 in-scope rows covered = 1.00 (INF-012 excluded by the spec); 11/12 = 0.917 counting it as unmapped
    26	unmapped_requirements: []
    27	unmapped_requirements_union: [INF-012 (excluded by the spec)]
    28	S_dev_density (union, UC-1): 1/12 = 0.083 counting INF-012; 0 otherwise
```

## Coverage slice

Rows you own: INF-002, INF-004, INF-007, INF-009, INF-010, INF-011, INF-012 (tests, docs, gates, staging rules and what the spec leaves out). See the matrix hunk above for the full table.
