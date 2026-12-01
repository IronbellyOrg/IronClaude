## T1 card excerpt


- The plan has 10 tasks in 3 phases. Tasks 2 to 5 name 2 + 5 + 4 + 1 = 12 source agents, which matches the 12 files with `model: sonnet` today (Grep `-l '^model: sonnet'` on `src/superclaude/agents/`, 2026-12-01, recorded in `artifacts/codegraph-grounding.md` in the plan package).
- The spec (source.md:18) says the docs sentences sit at lines "3, 33, 50 and 150"; Task 8 says "3, 33, 50 and 194". The grounding pre-check found the issue 932 text at 3, 33, 50 and 194, so the plan follows the live file. The plan does not tell the executor that the spec's 150 is stale.
- Task 7 says to add the new test "directly after `test_every_agent_has_an_explicit_model_outcome` (line 186)". That function spans lines 186 to 198 of `tests/skills/test_model_alias_policy.py` and the next test starts at line 201, so the insert point is after line 198, not line 186.
- Task 1's sweep covers `src/superclaude/skills`, `src/superclaude/commands`, `src/superclaude/cli` and the plugin skill and command trees. The spec names only the first three, so the plan is wider; no gap.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T06:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-916 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-916 (this review reads Markdown and one test file; use Read/Grep only)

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

### tests/skills/test_model_alias_policy.py:180-201
```python
   180	        if not _model_allowed(_rel(path), model):
   181	            bad.append(f"{_rel(path)}: {model!r}")
   182	    assert bad == []
   183	
   184	
   185	# D3 (issue 915): the owner requires one explicit model outcome per agent file.
   186	def test_every_agent_has_an_explicit_model_outcome() -> None:
   187	    """Every agent file states one ``model:`` value (owner decision D3, issue #915).
   188	
   189	    A file with no line silently inherits the caller's model. An explicit ``inherit``
   190	    (or an alias, tier id or pin) makes the choice visible, so an eval can tell a
   191	    deliberate inherit from a forgotten line. ``README.md`` is an index, not an agent.
   192	    """
   193	    missing = [
   194	        _rel(path)
   195	        for path in sorted((SRC / "agents").glob("*.md"))
   196	        if path.name != "README.md" and not _frontmatter_model(path)
   197	    ]
   198	    assert missing == [], f"agent files with no model line: {missing}"
   199	
   200	
   201	def test_agent_effort_is_one_its_named_model_accepts() -> None:
```

### tests/skills/test_model_alias_policy.py:320-331
```python
   320	    assert [step for step in steps if "--models" in step] == []
   321	
   322	
   323	def test_cleanup_audit_docs_match_the_audit_scanner_pin() -> None:
   324	    """audit-scanner pins sonnet, so the cleanup-audit docs do not say Haiku."""
   325	    assert _frontmatter_model(SRC / "agents/audit-scanner.md") == "sonnet"
   326	    files = [
   327	        *sorted((SRC / "skills/sc-cleanup-audit-protocol").rglob("*.md")),
   328	        SRC / "commands/cleanup-audit.md",
   329	    ]
   330	    assert [_rel(p) for p in files if "Haiku" in p.read_text(encoding="utf-8")] == []
   331	
```

### docs/reference/model-aliases.md:1-36
```markdown
     1	# Model aliases and ccsession tiers
     2	
     3	This page describes the model environment checked on 2026-11-29. The selection policy and agent-file route shipped in [PR #935](https://github.com/IronbellyOrg/IronClaude/pull/935) for issue #915 are current. [Issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) gave the 32 agents that had no model line an explicit `model: inherit`; the 12 agents that say `model: sonnet` keep that alias until [issue #932](https://github.com/IronbellyOrg/IronClaude/issues/932) is done, so this page does not claim the move of those 12 to tier IDs is complete.
     4	
     5	## The mapping
     6	
     7	In a ccsession tier workspace, the [launcher](../../src/superclaude/skills/ccsession-tag/ccsession) replaces an alias variable only when the workspace owner may use its tier. For an owner with access to all three tiers, the exports are:
     8	
     9	| Alias | Requested picker ID | Export |
    10	|---|---|---|
    11	| `opus` | `claude-gw-tier1a[1m]` | `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a[1m]` |
    12	| `sonnet` | `claude-gw-tier1b[1m]` | `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b[1m]` |
    13	| `haiku` | `claude-gw-tier2[1m]` | `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2[1m]` |
    14	
    15	These exact values were also observed in this workspace on 2026-11-29. They identify requested tiers, not the backend that answered. The `[1m]` suffix is part of the exported request; it does not prove a backend identity or override the configured tier/model windows.
    16	
    17	The launcher reads the owner's usable tiers through [models.py](../../src/superclaude/skills/ccsession-tag/models.py), using the same `tier_access` rules as the local proxy. A tier absent from that list leaves its variable exactly as inherited; an unreadable list leaves all three unchanged. An owner limited to tier2 and tier3 therefore gets only the haiku replacement above. The list is read before that launch's model-data refresh, so refreshed access/model data affects the next launch. Outside tier mode the launcher does not override these variables either: inherited settings, or Claude Code's own defaults when unset, remain in effect. No current machine-local defaults-file contents are assumed here.
    18	
    19	The existing [launcher tests](../../tests/unit/test_ccsession_tiers.py) cover full access, limited access, inherited values, missing tiers and non-tier launches.
    20	
    21	## Tier requests, named IDs and review seats
    22	
    23	A tier request selects a configured ordered fallback list. See [current tier contents and windows](../../src/superclaude/skills/ccsession-tag/MODEL-TIERS.md#1-tiers-at-a-glance) rather than a second copy of model names here. Tier settings and access can differ by workspace; packaged data alone is not proof of live availability. An agent file may name a tier outside the owner's role: the shim serves a request made for an agent from any tier (it is marked by the `x-claude-code-agent-id` header), while the picker, the start tier and the person's own `/model` choice keep the role limit.
    24	
    25	Named picker IDs select a model to try first, not a guaranteed backend. In [models.py](../../src/superclaude/skills/ccsession-tag/models.py), `gateway_alias` creates a lowercase `claude-gw-` name from a non-native model ID, sanitizing other punctuation to hyphens. `assign_aliases` adds `-2`, `-3` and so on for collisions in input order. Native Claude/Anthropic IDs retain their native spelling in the picker. Picker visibility is broader than what repository agent frontmatter may name; the policy below is the authority for that boundary.
    26	
    27	[review-tiers.default.json](../../src/superclaude/cli/review/data/review-tiers.default.json) has six gateway-tier alias entries, for tier1a, tier1b, tier2, tier2b, tier3 and tier4. Its three legacy keys `tier5a`, `tier5b` and `tier5c` instead hold `review-seat-5a`, `review-seat-5b` and `review-seat-5c`: labels for review-panel seats, **not ccsession tiers**. The 14 entries in its `names` map are display metadata, not a live served-model inventory or an agent-ID allow-list.
    28	
    29	## What a primitive may name
    30	
    31	The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces these boundaries:
    32	
    33	- Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A skill or command with no model field is still skipped. Every agent file except `README.md` states one explicit `model:` value: `inherit` for the 32 agents that had no line before issue #916, enforced by `test_every_agent_has_an_explicit_model_outcome`. The 12 agents that say `model: sonnet` keep that alias until issue #932 (role tier limits must not apply to models named in agent files) is done.
    34	- Ordinary agent frontmatter may also use a known tier picker ID or the picker ID of **any gateway model, whether or not it is in a tier** (owner decision of 2026-11-30, below), optionally ending in one `[1m]`. A picker ID is `claude-gw-` plus a lowercase slug of letters, digits, `.` and `-` (the spelling `gateway_alias` produces). Unknown tier-shaped names (`claude-gw-tier99`, `claude-gw-tier5a`), image-generation entries, malformed names, a doubled suffix and raw native IDs fail. Exact worker and owner pins below take precedence and do not gain this allowance.
    35	- Known tier names come from packaged [ccsession-models.json](../../src/superclaude/skills/ccsession-tag/ccsession-models.json). The repository cannot list every model the gateway serves, so for a model name the test checks the spelling, not existence: `claude-gw-made-up-1.0` passes the test and is simply not served. The tier models of the packaged review data (through `assign_aliases`) are the curated set the tests use for examples. Review seats and display metadata add nothing. This static allowance establishes neither workspace access nor gateway availability.
    36	- **A model outside every tier has no tier fallback chain.** `named_fallback` returns nothing for it, so the proxy forwards the request as sent: if the gateway does not serve that model to the user, the request fails with the gateway's own error and no other model answers. A tier ID or a tier model keeps its fallback chain (see "Named requests, failover and evaluation attribution").
```

## Coverage slice

Rows you own: INF-001, INF-003, INF-005, INF-006, INF-008, INF-010 (counts, line numbers, caller-override correctness). Matrix rows:

| id | source | quote | citation | mapped | result |
|---|---|---|---|---|---|
| INF-001 | inferred | "The 12 agents in `src/superclaude/agents/` whose frontmatter says `model: sonnet` change to exactly `model: claude-gw-tier1b`, in these batches (one task each, in this order):" | source.md:11 | Tasks 2, 3, 4, 5 | covered |
| INF-003 | inferred | "In the same batch, `test_cleanup_audit_docs_match_the_audit_scanner_pin` in `tests/skills/test_model_alias_policy.py` (it asserts `audit-scanner` says `sonnet`, around line 318) changes to expect `claude-gw-tier1b`" | source.md:13 | Task 3 | covered |
| INF-005 | inferred | "`workflow-reviser.md` together with its plugin mirror `plugins/superclaude/agents/workflow-reviser.md`" | source.md:15 | Task 5 | covered |
| INF-006 | inferred | "every agent copy in `plugins/superclaude/agents/` gets the same `model:` line as its source in `src/superclaude/agents/`" | source.md:16 | Tasks 5, 6 | covered |
| INF-008 | inferred | "Caller-override inventory before the first edit: for each of the 12 agents, which caller passes a per-call `model` that defeats the new frontmatter line" | source.md:17 | Task 1 (Task 2 depends on it) | covered |
| INF-010 | inferred | "Rewrite those sentences so they say the 12 agents now name `claude-gw-tier1b`, issue 932 is done (pull request 983), and `test_every_agent_has_an_explicit_model_outcome` plus the new plugin-parity test enforce the model lines." | source.md:18 | Task 8 | covered (plan reads lines 3, 33, 50, 194; spec says 150, stale) |
