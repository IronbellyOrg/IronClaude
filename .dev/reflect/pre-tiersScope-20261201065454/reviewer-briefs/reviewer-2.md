## T1 card excerpt


- 17 inferred requirement rows; 16 map to tasks and 1 (live proof, PR, result.md) is excluded by the spec itself ("Outside the plan"). Parsed ids: 0, so coverage is `parsed-sparse`. See `artifacts/coverage-matrix.md`.
- Task 10 acceptance counts 33 agent files: 12 sources + 1 plugin mirror = 13 files that change an existing line (`1 1`), plus 20 plugin copies that gain a line (`1 0`). The arithmetic matches Tasks 2 to 6.
- Task 6's pytest list covers the two tests that read `plugins/superclaude/agents/pm-agent.md` (`tests/commands/test_help_text_fixes.py:91`, `tests/skills/test_review_severity_rule.py:429`) and the byte-equality test for `implement-retry-adviser`. `tests/agents/test_workflow_reviser_readonly.py:53` covers the workflow-reviser mirror.
- Task 7's acceptance asks the executor to change a plugin copy temporarily and restore it byte for byte with a `git hash-object` check. The proof is useful, and it mutates a delivery file mid-task.
- Task 10 stages `.dev/tasks`, `.dev/issues/916`, the agent folders, the test and the docs page, but not `.dev/reflect/pre-tiersScope-*`, which `git check-ignore` shows is not ignored. That is outside the plan's acceptance list; the commit step after the plan must stage it.


Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T06:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-916 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-916 (this review reads Markdown and one test file; use Read/Grep only)

### .dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/source.md:1-30
```markdown
     1	# Issue 916, second part: move the 12 sonnet agents to claude-gw-tier1b
     2	
     3	Date: 2026-12-01. Repo: IronbellyOrg/IronClaude. Branch: clayphi/issue-916-tiers, from origin/integration at ded6fe01f. Base for the pull request: integration.
     4	
     5	## Why now
     6	
     7	Pull request 979 gave the 32 agents with no model line an explicit `model: inherit` and left the 12 agents that say `model: sonnet` alone, because moving them to `claude-gw-tier1b` would have stopped them for users with the Coder role Member (the proxy answers HTTP 400 for tier 1b). Issue 932 is closed: pull request 983 (merged 2026-12-01T06:47Z) makes the proxy serve an agent request for any tier whatever the person's role, using the header `x-claude-code-agent-id`. The blocker in `.dev/issues/916/blocker.md` is gone. The owner decision D13 on issue 915 says each agent that carries an alias gets the tier its alias already resolves to, so behaviour does not change: `sonnet` resolves to `claude-gw-tier1b`.
     8	
     9	## Scope
    10	
    11	1. The 12 agents in `src/superclaude/agents/` whose frontmatter says `model: sonnet` change to exactly `model: claude-gw-tier1b`, in these batches (one task each, in this order):
    12	   - Canary pair: `eval-run-reporter.md`, `eval-docs-loader.md`.
    13	   - Audit family of five: `audit-analyzer.md`, `audit-comparator.md`, `audit-consolidator.md`, `audit-scanner.md`, `audit-validator.md`. In the same batch, `test_cleanup_audit_docs_match_the_audit_scanner_pin` in `tests/skills/test_model_alias_policy.py` (it asserts `audit-scanner` says `sonnet`, around line 318) changes to expect `claude-gw-tier1b`; its docstring and name may keep saying the pin.
    14	   - Reviewer family of four: `confidence-calibrator.md`, `evidence-validator.md`, `reflect-reviewer.md`, `reuse-auditor.md`.
    15	   - `workflow-reviser.md` together with its plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (an existing test, `tests/agents/test_workflow_reviser_readonly.py`, requires the plugin copy to be byte-equal to the source).
    16	2. Plugin copies: every agent copy in `plugins/superclaude/agents/` gets the same `model:` line as its source in `src/superclaude/agents/` (the owner's question on plugin copies was not answered; this is the supervising session's recommendation and changes no behaviour for the `inherit` agents). Today `implement-retry-adviser.md` already has `model: inherit`, `workflow-reviser.md` has `model: sonnet` (moves with item 1), and these 20 plugin copies have no model line and get `model: inherit` as the last frontmatter line, directly before the closing `---`: backend-architect, business-panel-experts, deep-research-agent, deep-research, devops-architect, frontend-architect, learning-guide, performance-engineer, pm-agent, python-expert, quality-engineer, refactoring-expert, repo-index, requirements-analyst, root-cause-analyst, security-engineer, self-review, socratic-mentor, system-architect, technical-writer. A new test in `tests/skills/test_model_alias_policy.py`, placed beside `test_every_agent_has_an_explicit_model_outcome`, fails any plugin agent copy (README excluded) whose model line differs from its source's, naming the file.
    17	3. Caller-override inventory before the first edit: for each of the 12 agents, which caller passes a per-call `model` that defeats the new frontmatter line (a per-call model beats frontmatter), by a per-agent-name sweep of `src/superclaude/skills`, `src/superclaude/commands` and `src/superclaude/cli`, recorded in `.dev/issues/916/caller-override-inventory-tiers.md`. Known so far (read these, re-check them): the reflect protocol (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 7.1) starts `reflect-reviewer` with per-call model aliases by design; `src/superclaude/skills/sc-implement-protocol/refs/retry.md` lines 187 and 189 are for `implement-retry-adviser` (already `inherit`, not one of the 12). The inventory states the residual risk of `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form, which the repository cannot inventory.
    18	4. `docs/reference/model-aliases.md`: text added by pull request 979 says the 12 `sonnet` agents wait for issue 932 (lines 3, 33, 50 and 150 at the time of writing). Rewrite those sentences so they say the 12 agents now name `claude-gw-tier1b`, issue 932 is done (pull request 983), and `test_every_agent_has_an_explicit_model_outcome` plus the new plugin-parity test enforce the model lines. Read each line first; change only text this edit makes false. No undated native model id (for example `claude-sonnet-5-5`) is added anywhere.
    19	5. `.dev/issues/916/blocker.md`: add a short `Resolved` section at the top (date 2026-12-01, issue 932 closed by pull request 983, the move done in this change) and keep the rest as history.
    20	
    21	## Constraints
    22	
    23	- Do not touch the 2 `opus` owner exceptions (`auggie-reviewer.md`, `eval-suite-author.md`), `sc-bare-review`, the 3 `issue-worker-t1/t2/t3.md` pins, any per-call alias inside a skill, any `effort:`, `tools:` or `permissionMode:` line, or the 32 source agents that already say `model: inherit`.
    24	- The edited line is exactly `model: claude-gw-tier1b` (12 source files and the one plugin mirror) or exactly `model: inherit` (the 20 plugin copies), and it keeps its position in the frontmatter.
    25	- Edit `src/superclaude/`, `plugins/superclaude/agents/`, the one test file, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/` except `.claude/settings.json`.
    26	- The final local gates: `uv run pytest tests/skills/test_model_alias_policy.py`, `make lint`, `uv run ruff format --check` on the changed Python file, `make verify-sync`, and a wide run of `tests/skills tests/agents tests/commands tests/audit tests/troubleshoot tests/cli tests/pr_submit tests/unit/test_cli_install.py` with an empty `XDG_CONFIG_HOME` (this workstation's global git ignore makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail otherwise).
    27	
    28	## Outside the plan (done by the agent afterwards)
    29	
    30	A live proof through the gateway in a fresh session whose `CCSESSION_TIER_RULES` is the Member rule `*=tier2:tier2,tier2b,tier3,tier4`, calling at least two moved agents with no model argument, with the proxy log showing tier 1b served them, saved under `.dev/issues/916/`; then the pull request with `/sc:pr-submit --monitor 3`, every review comment handled, no merge, and `.dev/issues/916/result.md` rewritten when green.
```

### .dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md:1-128
```markdown
     1	---
     2	schema: workflow-plan/1.2
     3	source: ./source.md
     4	strategy: systematic
     5	depth: quick
     6	slug: TASK-WF-tiersScope-20261201-064958
     7	version: "1"
     8	priority: Medium
     9	created_date: "2026-12-01"
    10	---
    11	
    12	# Move the 12 `model: sonnet` agents to `claude-gw-tier1b` and mirror every model line into the plugin copies (issue 916, second part)
    13	
    14	Source: ./source.md
    15	Goal: The 12 agents that say `model: sonnet` name `claude-gw-tier1b` in batches, every plugin agent copy carries the same model line as its source, a test enforces that, and the docs and blocker note say the work is done.
    16	
    17	## Constraints
    18	
    19	- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
    20	- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
    21	- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
    22	- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
    23	
    24	## Phase 1: Check the callers, then move the 12 agents in batches
    25	
    26	## Task 1: Write the caller-override inventory for the 12 agents
    27	
    28	Create `.dev/issues/916/caller-override-inventory-tiers.md` and save the sweep command as `.dev/issues/916/sweep-callers-tiers.sh`. The sweep matches each of the 12 names (`audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser`) as plain text in `src/superclaude/skills`, `src/superclaude/commands`, `src/superclaude/cli`, `plugins/superclaude/skills` and `plugins/superclaude/commands`, and keeps the hits that sit within a few lines of a per-call `model` value (a per-call `model` beats the agent's frontmatter). The inventory lists, per agent, each such caller with file and line, or says none was found. It must read and cite `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 (it starts `reflect-reviewer` with per-call model aliases by design, so tier 1b never applies on that path) and the `workflow-reviser` start in `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. It states that the list may be incomplete and the residual risk that `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form cannot be inventoried from the repository.
    29	
    30	Acceptance criteria:
    31	- `.dev/issues/916/caller-override-inventory-tiers.md` has one entry for each of the 12 agents, each with either a file and line for every caller that passes a per-call model or the words "none found".
    32	- The file cites `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 with a line number read from the live file, states that the list may be incomplete, and states the `CLAUDE_CODE_SUBAGENT_MODEL` residual risk.
    33	- `.dev/issues/916/sweep-callers-tiers.sh` exists and rerunning it prints the hits the inventory cites.
    34	
    35	## Task 2: Move the canary pair to `claude-gw-tier1b`
    36	
    37	Depends on: Task 1
    38	
    39	In `src/superclaude/agents/eval-run-reporter.md` and `src/superclaude/agents/eval-docs-loader.md` change the line `model: sonnet` to `model: claude-gw-tier1b`. Run `make sync-dev` after the edit.
    40	
    41	Acceptance criteria:
    42	- Each of the two files has exactly one `model:` line and its value is `claude-gw-tier1b`; `git diff --numstat` shows `1 1` for each of them and no other file changed in this task.
    43	- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py tests/agents -q` passes, which shows the policy test accepts the tier id for an ordinary agent and `tests/agents/test_codegraph_rosters.py` still passes.
    44	
    45	## Task 3: Move the audit family and its test expectation in the same batch
    46	
    47	Depends on: Task 2
    48	
    49	In `src/superclaude/agents/audit-analyzer.md`, `audit-comparator.md`, `audit-consolidator.md`, `audit-scanner.md` and `audit-validator.md` (all under `src/superclaude/agents/`) change `model: sonnet` to `model: claude-gw-tier1b`. In `tests/skills/test_model_alias_policy.py` change the assertion in `test_cleanup_audit_docs_match_the_audit_scanner_pin` (line 325, `== "sonnet"`) to expect `claude-gw-tier1b`; update its docstring to say `audit-scanner` names tier 1b so the cleanup-audit docs do not say Haiku, and keep the function name. Run `make sync-dev` after the edits.
    50	
    51	Acceptance criteria:
    52	- Each of the five files has exactly one `model:` line with the value `claude-gw-tier1b`, `git diff --numstat` shows `1 1` for each, and the only test line changed is the audit-scanner assertion and its docstring.
    53	- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py tests/audit tests/agents -q` passes.
    54	
    55	## Task 4: Move the reviewer family
    56	
    57	Depends on: Task 3
    58	
    59	In `src/superclaude/agents/confidence-calibrator.md`, `evidence-validator.md`, `reflect-reviewer.md` and `reuse-auditor.md` (all under `src/superclaude/agents/`) change `model: sonnet` to `model: claude-gw-tier1b`. Run `make sync-dev` after the edits.
    60	
    61	Acceptance criteria:
    62	- Each of the four files has exactly one `model:` line with the value `claude-gw-tier1b`, and `git diff --numstat` shows `1 1` for each.
    63	- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py tests/cli/reflect tests/troubleshoot tests/pr_submit tests/agents tests/skills/test_review_severity_rule.py tests/skills/test_codegraph_adoption.py tests/skills/test_worker_contract.py -q` passes.
    64	
    65	## Task 5: Move `workflow-reviser` together with its plugin mirror
    66	
    67	Depends on: Task 4
    68	
    69	In `src/superclaude/agents/workflow-reviser.md` and `plugins/superclaude/agents/workflow-reviser.md` change `model: sonnet` to `model: claude-gw-tier1b`. The two files must stay byte-equal, because `tests/agents/test_workflow_reviser_readonly.py` requires it. Run `make sync-dev` after the edits.
    70	
    71	Acceptance criteria:
    72	- Both files have exactly one `model:` line with the value `claude-gw-tier1b`, `git diff --numstat` shows `1 1` for each, and `cmp src/superclaude/agents/workflow-reviser.md plugins/superclaude/agents/workflow-reviser.md` prints nothing.
    73	- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/agents/test_workflow_reviser_readonly.py tests/skills/test_model_alias_policy.py -q` passes, and `grep -l '^model: sonnet' src/superclaude/agents/*.md` prints nothing.
    74	
    75	## Phase 2: Mirror the model lines into the plugin copies and pin them with a test
    76	
    77	## Task 6: Give the 20 plugin agent copies their source's `model: inherit` line
    78	
    79	Depends on: Task 5
    80	
    81	In each of these files under `plugins/superclaude/agents/` add the line `model: inherit` as the last frontmatter line, directly before the closing `---`: `backend-architect.md`, `business-panel-experts.md`, `deep-research-agent.md`, `deep-research.md`, `devops-architect.md`, `frontend-architect.md`, `learning-guide.md`, `performance-engineer.md`, `pm-agent.md`, `python-expert.md`, `quality-engineer.md`, `refactoring-expert.md`, `repo-index.md`, `requirements-analyst.md`, `root-cause-analyst.md`, `security-engineer.md`, `self-review.md`, `socratic-mentor.md`, `system-architect.md`, `technical-writer.md`. Read each file's frontmatter first: some end with a `tools:` list or other keys, and the new line goes after the last of them. `implement-retry-adviser.md` already says `model: inherit` and is not edited.
    82	
    83	Acceptance criteria:
    84	- Each of the 20 files has exactly one `model:` line with the value `inherit`, the line directly before the closing `---`, and `git diff --numstat` shows `1 0` for each; no `tools:`, `effort:` or `permissionMode:` line of any of them changed.
    85	- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/commands/test_help_text_fixes.py tests/skills/test_review_severity_rule.py tests/skills/test_task_workspace_lifecycle.py tests/agents -q` passes, which covers the plugin `pm-agent.md` text checks and the plugin `implement-retry-adviser.md` byte-equality test.
    86	
    87	## Task 7: Add the plugin-parity test
    88	
    89	Depends on: Task 2, Task 3, Task 4, Task 5, Task 6
    90	
    91	In `tests/skills/test_model_alias_policy.py`, directly after `test_every_agent_has_an_explicit_model_outcome` (line 186), add `test_plugin_agent_copies_carry_their_sources_model_line`. For every `plugins/superclaude/agents/*.md` it reads the model with `_frontmatter_model` and compares it with the same file name under `src/superclaude/agents/`; it fails with a message naming each plugin file whose model line differs or whose source is missing, and hard-codes no count. Put a one-line comment above it saying the plugin copies mirror their sources' model line (issue 916). Prove it fails: temporarily change the model line of one plugin copy, see the test fail and name that file, and restore the file byte for byte (compare `git hash-object` before and after).
    92	
    93	Acceptance criteria:
    94	- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py -v` passes and lists the new test as passed.
    95	- The temporary change made the new test fail with the plugin file name in the message, and the restored file has the same `git hash-object` as before; the log is saved under `./artifacts/t7-test.log`.
    96	- `uv run ruff check tests/skills/test_model_alias_policy.py` and `uv run ruff format --check tests/skills/test_model_alias_policy.py` both pass.
    97	
    98	## Phase 3: Docs, blocker note and the final gates
    99	
   100	## Task 8: Rewrite the documentation sentences that say the 12 agents wait
   101	
   102	Depends on: Task 7
   103	
   104	In `docs/reference/model-aliases.md` read lines 3, 33, 50 and 194 (they carry the sentences pull request 979 added: the 12 `sonnet` agents wait for issue 932). Rewrite them so they say: the 12 agents now name `claude-gw-tier1b`; issue 932 is done (pull request 983: the proxy serves an agent request for any tier whatever the person's role, while the person's own `/model` choice keeps the role limit); and `test_every_agent_has_an_explicit_model_outcome` and `test_plugin_agent_copies_carry_their_sources_model_line` enforce the model lines. Change only text this edit makes false, and add no undated native model id.
   105	
   106	Acceptance criteria:
   107	- `grep -nE "waits? for \[?issue #?932|until \[?issue #?932|after issue #932|keep that alias" docs/reference/model-aliases.md` prints nothing, and the page names `test_plugin_agent_copies_carry_their_sources_model_line` by its function name.
   108	- `git diff` of the page adds no line containing `claude-sonnet-`, `claude-opus-`, `claude-haiku-` or `claude-fable-` followed by a digit.
   109	
   110	## Task 9: Mark the blocker resolved
   111	
   112	Depends on: Task 8
   113	
   114	At the top of `.dev/issues/916/blocker.md`, directly under the title, add a `## Resolved` section: date 2026-12-01, issue 932 closed by pull request 983, the 12 `sonnet` agents and the `workflow-reviser` plugin mirror moved to `model: claude-gw-tier1b` in this change (branch `clayphi/issue-916-tiers`), and the line "The text below is the history of the blocker." Keep every other line of the file.
   115	
   116	Acceptance criteria:
   117	- `.dev/issues/916/blocker.md` starts with its title, then a `## Resolved` section that names issue 932, pull request 983 and the date, and the rest of the file is byte-identical to before (`git diff --numstat` shows only added lines).
   118	
   119	## Task 10: Run the final local gates and check the staged set
   120	
   121	Depends on: Task 9
   122	
   123	Run `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check tests/skills/test_model_alias_policy.py`, and the wide run `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills tests/agents tests/commands tests/audit tests/troubleshoot tests/cli tests/pr_submit tests/unit/test_cli_install.py -q`, saving each output under `./artifacts/t10-gates.log` and `./artifacts/t10-pytest.log`. Then stage `.dev/tasks`, `.dev/issues/916`, `src/superclaude/agents`, `plugins/superclaude/agents`, `tests/skills/test_model_alias_policy.py` and `docs/reference/model-aliases.md`, and save `git diff --cached --name-only` and `git diff --cached --numstat -- src/superclaude/agents plugins/superclaude/agents` under `./artifacts/t10-stage.log`.
   124	
   125	Acceptance criteria:
   126	- `make verify-sync`, `make lint` and the format check exit 0, and the wide pytest run reports zero failures.
   127	- `git diff --cached --name-only` lists no path starting with `.claude/` other than `.claude/settings.json`.
   128	- The staged agent files are exactly the 12 sources of Tasks 2 to 5 plus the 21 plugin files of Tasks 5 and 6 (33 in all), with `1 1` for each of the 13 files that changed an existing line and `1 0` for each of the 20 plugin copies that gained a line.
```

### .dev/reflect/pre-tiersScope-20261201065454/artifacts/coverage-matrix.md:1-33
```markdown
     1	# Coverage matrix (UC-1, Step 1B.0)
     2	
     3	Pass 1 (regex `R-|REQ-|SPEC-|T-` ids): 0 parsed ids in source.md. parsed_count = 0.
     4	Pass 2 (inference): 16 in-scope inferred rows plus 1 excluded row. inferred_count (17) > parsed_count (0), so `coverage_degraded: parsed-sparse` and the Tier-1 stop is forbidden (Step 1B.2b); route to Tier 2.
     5	Matching note: the deterministic content-word containment script was not run (no CLI call made); the mapping below is a manual orchestrator mapping, recorded as `degraded_components: coverage-mapping:manual`.
     6	
     7	Spec = `.dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/source.md` (every citation is a line of that file). Plan = `.dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md`.
     8	
     9	| id | source | quote (verbatim, spec) | citation | mapped task / section | result |
    10	|---|---|---|---|---|---|
    11	| INF-001 | inferred | "The 12 agents in `src/superclaude/agents/` whose frontmatter says `model: sonnet` change to exactly `model: claude-gw-tier1b`, in these batches (one task each, in this order):" | source.md:11 | Tasks 2, 3, 4, 5 | covered |
    12	| INF-002 | inferred | "Canary pair: `eval-run-reporter.md`, `eval-docs-loader.md`." | source.md:12 | Task 2 | covered |
    13	| INF-003 | inferred | "In the same batch, `test_cleanup_audit_docs_match_the_audit_scanner_pin` in `tests/skills/test_model_alias_policy.py` (it asserts `audit-scanner` says `sonnet`, around line 318) changes to expect `claude-gw-tier1b`" | source.md:13 | Task 3 | covered |
    14	| INF-004 | inferred | "Reviewer family of four: `confidence-calibrator.md`, `evidence-validator.md`, `reflect-reviewer.md`, `reuse-auditor.md`." | source.md:14 | Task 4 | covered |
    15	| INF-005 | inferred | "`workflow-reviser.md` together with its plugin mirror `plugins/superclaude/agents/workflow-reviser.md`" | source.md:15 | Task 5 | covered |
    16	| INF-006 | inferred | "every agent copy in `plugins/superclaude/agents/` gets the same `model:` line as its source in `src/superclaude/agents/`" | source.md:16 | Tasks 5, 6 | covered |
    17	| INF-007 | inferred | "A new test in `tests/skills/test_model_alias_policy.py`, placed beside `test_every_agent_has_an_explicit_model_outcome`, fails any plugin agent copy (README excluded) whose model line differs from its source's, naming the file." | source.md:16 | Task 7 | covered |
    18	| INF-008 | inferred | "Caller-override inventory before the first edit: for each of the 12 agents, which caller passes a per-call `model` that defeats the new frontmatter line" | source.md:17 | Task 1 (Task 2 depends on it) | covered |
    19	| INF-009 | inferred | "The inventory states the residual risk of `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form, which the repository cannot inventory." | source.md:17 | Task 1 acceptance | covered |
    20	| INF-010 | inferred | "Rewrite those sentences so they say the 12 agents now name `claude-gw-tier1b`, issue 932 is done (pull request 983), and `test_every_agent_has_an_explicit_model_outcome` plus the new plugin-parity test enforce the model lines." | source.md:18 | Task 8 | covered (plan reads lines 3, 33, 50, 194; spec says 150, stale) |
    21	| INF-011 | inferred | "No undated native model id (for example `claude-sonnet-5-5`) is added anywhere." | source.md:18 | Constraints bullet 2; Task 8 acceptance | covered |
    22	| INF-012 | inferred | "add a short `Resolved` section at the top (date 2026-12-01, issue 932 closed by pull request 983, the move done in this change) and keep the rest as history." | source.md:19 | Task 9 | covered |
    23	| INF-013 | inferred | "Do not touch the 2 `opus` owner exceptions (`auggie-reviewer.md`, `eval-suite-author.md`), `sc-bare-review`, the 3 `issue-worker-t1/t2/t3.md` pins, any per-call alias inside a skill, any `effort:`, `tools:` or `permissionMode:` line, or the 32 source agents that already say `model: inherit`." | source.md:23 | Constraints bullet 1 | covered |
    24	| INF-014 | inferred | "The edited line is exactly `model: claude-gw-tier1b` (12 source files and the one plugin mirror) or exactly `model: inherit` (the 20 plugin copies), and it keeps its position in the frontmatter." | source.md:24 | Constraints bullet 2; Tasks 2-6 acceptance | covered |
    25	| INF-015 | inferred | "Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/` except `.claude/settings.json`." | source.md:25 | Tasks 2-5 (sync-dev), Task 10 | covered |
    26	| INF-016 | inferred | "The final local gates: `uv run pytest tests/skills/test_model_alias_policy.py`, `make lint`, `uv run ruff format --check` on the changed Python file, `make verify-sync`, and a wide run of `tests/skills tests/agents tests/commands tests/audit tests/troubleshoot tests/cli tests/pr_submit tests/unit/test_cli_install.py` with an empty `XDG_CONFIG_HOME`" | source.md:26 | Task 10; Constraints bullet 4 | covered |
    27	| INF-017 | inferred | "A live proof through the gateway in a fresh session whose `CCSESSION_TIER_RULES` is the Member rule `*=tier2:tier2,tier2b,tier3,tier4`, calling at least two moved agents with no model argument" | source.md:30 | none, excluded by the spec itself ("Outside the plan") | excluded-by-spec |
    28	
    29	coverage_pct (parsed-only): null (0 parsed rows)
    30	coverage_pct_union: 16/16 in-scope rows covered = 1.00 (INF-017 excluded by the spec); 16/17 = 0.941 counting it as unmapped
    31	unmapped_requirements: []
    32	unmapped_requirements_union: [INF-017 (excluded by the spec)]
    33	S_dev_density (union, UC-1): 1/17 = 0.059 counting INF-017; 0 otherwise
```

### tests/skills/test_model_alias_policy.py:120-135
```python
   120	
   121	
   122	def _frontmatter_value(path: Path, name: str) -> str | None:
   123	    text = path.read_text(encoding="utf-8")
   124	    if not text.startswith("---\n"):
   125	        return None
   126	    head = text[4:].split("\n---\n", 1)[0]
   127	    for line in head.splitlines():
   128	        key, _, value = line.partition(":")
   129	        if key.strip() == name:
   130	            return value.strip().strip("\"'")
   131	    return None
   132	
   133	
   134	def _frontmatter_model(path: Path) -> str | None:
   135	    return _frontmatter_value(path, "model")
```

## Coverage slice

Rows you own: INF-002, INF-004, INF-007, INF-009, INF-012, INF-014, INF-015, INF-016, INF-017 (acceptance checks, gates, staged set). Matrix rows:

| id | source | quote | citation | mapped | result |
|---|---|---|---|---|---|
| INF-002 | inferred | "Canary pair: `eval-run-reporter.md`, `eval-docs-loader.md`." | source.md:12 | Task 2 | covered |
| INF-004 | inferred | "Reviewer family of four: `confidence-calibrator.md`, `evidence-validator.md`, `reflect-reviewer.md`, `reuse-auditor.md`." | source.md:14 | Task 4 | covered |
| INF-007 | inferred | "A new test in `tests/skills/test_model_alias_policy.py`, placed beside `test_every_agent_has_an_explicit_model_outcome`, fails any plugin agent copy (README excluded) whose model line differs from its source's, naming the file." | source.md:16 | Task 7 | covered |
| INF-009 | inferred | "The inventory states the residual risk of `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form, which the repository cannot inventory." | source.md:17 | Task 1 acceptance | covered |
| INF-012 | inferred | "add a short `Resolved` section at the top (date 2026-12-01, issue 932 closed by pull request 983, the move done in this change) and keep the rest as history." | source.md:19 | Task 9 | covered |
| INF-014 | inferred | "The edited line is exactly `model: claude-gw-tier1b` (12 source files and the one plugin mirror) or exactly `model: inherit` (the 20 plugin copies), and it keeps its position in the frontmatter." | source.md:24 | Constraints bullet 2; Tasks 2-6 acceptance | covered |
| INF-015 | inferred | "Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/` except `.claude/settings.json`." | source.md:25 | Tasks 2-5 (sync-dev), Task 10 | covered |
| INF-016 | inferred | "The final local gates: `uv run pytest tests/skills/test_model_alias_policy.py`, `make lint`, `uv run ruff format --check` on the changed Python file, `make verify-sync`, and a wide run of `tests/skills tests/agents tests/commands tests/audit tests/troubleshoot tests/cli tests/pr_submit tests/unit/test_cli_install.py` with an empty `XDG_CONFIG_HOME`" | source.md:26 | Task 10; Constraints bullet 4 | covered |
| INF-017 | inferred | "A live proof through the gateway in a fresh session whose `CCSESSION_TIER_RULES` is the Member rule `*=tier2:tier2,tier2b,tier3,tier4`, calling at least two moved agents with no model argument" | source.md:30 | none, excluded by the spec itself ("Outside the plan") | excluded-by-spec |
