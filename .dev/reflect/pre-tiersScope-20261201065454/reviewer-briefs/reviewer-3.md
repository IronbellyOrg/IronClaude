## T1 card excerpt


- The new test reuses `_frontmatter_model` (test file line 134) and `_rel` (line 118); no new helper is added.
- No allow-list needs a change for `claude-gw-tier1b` in an ordinary agent: `_model_allowed` (lines 152 to 161) accepts any id in `TIER_IDS` (lines 67 to 72) under `src/superclaude/agents/`, the parametrized `test_ordinary_agent_model_boundary` (line 382) already covers every tier id, and `test_tier_ids_appear_only_in_allowed_paths` (line 228) allows `src/superclaude/agents/`.
- The `sonnet` alias exports `claude-gw-tier1b[1m]` (`docs/reference/model-aliases.md` lines 11 to 13) while the new line is the bare id `claude-gw-tier1b`. The docs say the `[1m]` suffix does not raise or lower any window (lines 15 and 167). So "no behaviour change" is plausible but the served model for the bare id is UNVERIFIED until the live proof.
- The plan keeps `test_cleanup_audit_docs_match_the_audit_scanner_pin` by name and updates its docstring; it is the only test line in the repo that asserts `sonnet` for these agents (Grep of `tests/`, grounding artifact).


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

### tests/skills/test_model_alias_policy.py:60-72
```python
    60	_MODEL_HELPERS = runpy.run_path(str(SRC / "skills/ccsession-tag/models.py"))
    61	_REVIEW_TIERS = json.loads(
    62	    (SRC / "cli/review/data/review-tiers.default.json").read_text(encoding="utf-8")
    63	)["aliases"]
    64	_TIER_DATA = [
    65	    row for row in _REVIEW_TIERS.values() if row["alias"].startswith("claude-gw-tier")
    66	]
    67	TIER_IDS = {
    68	    f"claude-gw-{tier}"
    69	    for tier in json.loads(
    70	        (SRC / "skills/ccsession-tag/ccsession-models.json").read_text(encoding="utf-8")
    71	    )["tiers"]
    72	}
```

### tests/skills/test_model_alias_policy.py:118-161
```python
   118	def _rel(path: Path) -> str:
   119	    return path.relative_to(ROOT).as_posix()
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
   136	
   137	
   138	def _effort_allowed(model: str, effort: str | None) -> bool:
   139	    refused = REFUSED_EFFORTS.get(model.removesuffix("[1m]"))
   140	    return refused is None or (effort is not None and effort not in refused)
   141	
   142	
   143	def _markdown_under(*dirs: str) -> list[Path]:
   144	    found = []
   145	    for name in dirs:
   146	        for path in sorted((SRC / name).rglob("*.md")):
   147	            if "skills/ccsession-tag/" not in path.as_posix():
   148	                found.append(path)
   149	    return found
   150	
   151	
   152	def _model_allowed(rel: str, model: str) -> bool:
   153	    if rel in ISSUE_WORKER_PINS:
   154	        return model == ISSUE_WORKER_PINS[rel]
   155	    if rel in OWNER_MODEL_PINS:
   156	        return model == OWNER_MODEL_PINS[rel]
   157	    if model in ALIASES:
   158	        return True
   159	    return rel.startswith(MODEL_ID_LOCATIONS[0]) and _gateway_id_allowed(
   160	        model.removesuffix("[1m]")
   161	    )
```

### tests/skills/test_model_alias_policy.py:380-388
```python
   380	
   381	
   382	@pytest.mark.parametrize("model", sorted(ALIASES | TIER_IDS | NAMED_IDS))
   383	@pytest.mark.parametrize("suffix", ["", "[1m]"])
   384	def test_ordinary_agent_model_boundary(model: str, suffix: str) -> None:
   385	    value = model + suffix
   386	    expected = not suffix or model not in ALIASES
   387	    assert _model_allowed("src/superclaude/agents/example.md", value) == expected
   388	
```

### docs/reference/model-aliases.md:9-16
```markdown
     9	| Alias | Requested picker ID | Export |
    10	|---|---|---|
    11	| `opus` | `claude-gw-tier1a[1m]` | `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a[1m]` |
    12	| `sonnet` | `claude-gw-tier1b[1m]` | `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b[1m]` |
    13	| `haiku` | `claude-gw-tier2[1m]` | `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2[1m]` |
    14	
    15	These exact values were also observed in this workspace on 2026-11-29. They identify requested tiers, not the backend that answered. The `[1m]` suffix is part of the exported request; it does not prove a backend identity or override the configured tier/model windows.
    16	
```

## Coverage slice

Rows you own: INF-011, INF-013 (constraints that keep the change minimal and inside its lane). Matrix rows:

| id | source | quote | citation | mapped | result |
|---|---|---|---|---|---|
| INF-011 | inferred | "No undated native model id (for example `claude-sonnet-5-5`) is added anywhere." | source.md:18 | Constraints bullet 2; Task 8 acceptance | covered |
| INF-013 | inferred | "Do not touch the 2 `opus` owner exceptions (`auggie-reviewer.md`, `eval-suite-author.md`), `sc-bare-review`, the 3 `issue-worker-t1/t2/t3.md` pins, any per-call alias inside a skill, any `effort:`, `tools:` or `permissionMode:` line, or the 32 source agents that already say `model: inherit`." | source.md:23 | Constraints bullet 1 | covered |
