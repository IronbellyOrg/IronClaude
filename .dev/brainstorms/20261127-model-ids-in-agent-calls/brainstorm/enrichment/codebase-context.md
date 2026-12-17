# Codebase context: model ids in agent calls

Research date 2026-11-27. Repo root /home/coder/workspaces/worktrees/IronClaude/Coordinator. Read-only research. Line numbers re-read this session.

## 1. Agent files (/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/agents/)

Counts: 51 files total. README.md is one of them and is NOT an agent (it is a plain "# SuperClaude Agents" index with no frontmatter), so there are 50 agents.
- `model: sonnet`: 12. audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator, confidence-calibrator, eval-docs-loader, eval-run-reporter, evidence-validator, reflect-reviewer, reuse-auditor, workflow-reviser.
- `model: opus`: 2. auggie-reviewer.md and eval-suite-author.md.
- `model: haiku`: 0. `model: inherit`: 0.
- Tier pins: 3. issue-worker-t1.md = `claude-gw-tier1b`, issue-worker-t2.md = `claude-gw-tier2`, issue-worker-t3.md = `claude-gw-tier2b`.
- No `model:` line: 33 agents (every other file: backend-architect, business-panel-experts, debate-orchestrator, deep-research(-agent), devops-architect, frontend-architect, implement-retry-adviser, learning-guide, merge-executor, performance-engineer, pm-agent, python-expert, quality-engineer, refactoring-expert, repo-index, requirements-analyst, rf-* (8 files), root-cause-analyst, security-engineer, self-review, socratic-mentor, system-architect, technical-writer, troubleshoot-analyst). Those inherit by default.
- `effort:` appears in 2 files: implement-retry-adviser.md `effort: high`; issue-worker-t3.md `effort: low`. All others none.

Frontmatter `model:` elsewhere (grep `^model:`):
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-bare-review/SKILL.md:5 `model: sonnet`.
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/*.md: none.
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/plugins/superclaude/agents/workflow-reviser.md:6 `model: sonnet` (the only plugins hit).

## 2. Policy test: /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py

Constants and regexes:
- `ALIASES = {"opus","sonnet","haiku","inherit"}` (line 24).
- `ISSUE_WORKER_PINS` (lines 29-33): t3 -> claude-gw-tier2b, t2 -> claude-gw-tier2, t1 -> claude-gw-tier1b (keyed by repo-relative path).
- `TIER_TEXT_ALLOWED` (lines 38-44): the three pin files, `src/superclaude/skills/sc-issue-protocol/`, `src/superclaude/skills/ccsession-tag/`, `src/superclaude/cli/review/data/`.
- `RESIDUAL_FULL_IDS: dict = {}` (line 48), empty.
- `TIER_TEXT_DIRS = (agents, commands, skills, cli, hooks, core)` (line 50); `TEXT_SUFFIXES` (line 51).
- `FULL_ID = ^claude-(opus|sonnet|haiku|fable)-\d` (line 52).
- `MODEL_FLAG_WITH_FULL_ID = --models?[ =]+`?claude-(opus|sonnet|haiku|fable)-\d` (lines 53-55).

Tests:
- `test_frontmatter_model_is_an_alias_when_present` (83-101): reads frontmatter `model:` of agents/*.md, skills/*/SKILL.md, commands/*.md. A pin file must equal its pinned id exactly (96-98); any other file must be in ALIASES (99-100). Reads Markdown.
- `test_tier_ids_appear_only_in_allowed_paths` (104-119): the text `claude-gw-tier` may not appear in any .md/.py/.json/.yaml/.yml/.sh/.txt/.toml under agents, commands, skills, cli, hooks, core except the allow-list. Reads Markdown and Python and JSON.
- `test_python_selection_constants_are_not_full_model_ids` (139-161): ast-parses every src .py (skips ccsession-tag), fails on any non-docstring string constant matching FULL_ID. Python only.
- `test_markdown_does_not_pass_full_model_ids_to_model_flags` (164-173): lines in agents/commands/skills .md (not ccsession-tag) with `--model(s) claude-<opus|sonnet|haiku|fable>-<digit>`. Markdown only.
- `test_reflect_default_model_is_an_alias` (176-180): imports superclaude.cli.reflect.commands, asserts `_DEFAULT_MODEL in ALIASES`. Python.
- `test_d12_manual_test_does_not_pin_the_old_reflect_model` (183-188): docs/testing/v5.0.0/user/D12-reflect.md lacks `claude-opus-4-8`.
- `test_issue_chains_use_the_default_brainstorm_models` (191-196): sc-issue-protocol/refs/chains.md `/sc:brainstorm` steps contain no `--models`.
- `test_cleanup_audit_docs_match_the_audit_scanner_pin` (199-206): audit-scanner frontmatter == sonnet; cleanup-audit docs do not say "Haiku".
- `test_retry_ladder_uses_the_variable_names_the_workspace_exports` (217-228): retry refs avoid `T[0-4]_Model`, name T2bModel01, T2Model02, T1Model01, T1Model02.
- `test_mapping_document_states_the_exports_and_tiers_exist` (231-243): docs/reference/model-aliases.md has the three exports (OPUS=claude-gw-tier1a, SONNET=claude-gw-tier1b, HAIKU=claude-gw-tier2); ccsession-models.json tiers contain tier1a, tier1b, tier2.
- `test_issue_worker_allow_list_entries_exist` (246-249, parametrized): the three pin files exist.

What fails if an agent file gets a new model (a non-pin agent, e.g. rf-qa.md, or a pin file changed):
- `model: claude-gw-tier2` in a NON-pin agent: `test_frontmatter_model_is_an_alias_when_present` FAILS (not in ALIASES, no pin entry) AND `test_tier_ids_appear_only_in_allowed_paths` FAILS (text `claude-gw-tier` in agents/ outside the allow-list). Two failures.
- `model: claude-gw-glm-5.3` in a non-pin agent: only `test_frontmatter_model_is_an_alias_when_present` FAILS. The tier-text test does not fire because the string has no `claude-gw-tier`. The full-id tests do not fire (they look for claude-opus/sonnet/haiku/fable-digit, and only in Python constants or `--model` flags).
- Putting either value into a pin file (e.g. issue-worker-t1.md): the frontmatter test fails because the model must equal the pinned id exactly (lines 96-98). The pin map would need an edit.
- `model: claude-sonnet-5-5` (a full native id) in an agent: frontmatter test FAILS (not an alias). The full-id regex tests do not catch it in agent frontmatter.
- Tests that read only Python: python_selection_constants, reflect_default_model. Tests that read only Markdown: markdown_does_not_pass, issue_chains, cleanup_audit_docs, retry_ladder, d12. JSON-aware: tier_ids (all text suffixes) and mapping_document.

## 3. Other consumers of agent `model:` or alias names (src/superclaude)

- Nothing in Python parses agent frontmatter `model:` in src/superclaude/cli. Only the policy test above reads it. (Searched for `count_model_aliases`, `_DEFAULT_MODEL`, `ANTHROPIC_DEFAULT_`, `CLAUDE_CODE_SUBAGENT_MODEL`; the last one has NO hits in src/superclaude.)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/reflect/commands.py:37 `_DEFAULT_MODEL = "opus"`; line 365 `model = os.environ.get("ANTHROPIC_MODEL","").strip() or _DEFAULT_MODEL`. Comment lines 29-36 say tier diversity comes from the `ANTHROPIC_DEFAULT_*` aliases.
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/reflect/runner.py:41-43 the three `ANTHROPIC_DEFAULT_{OPUS,SONNET,HAIKU}_MODEL` names; :291 `count_model_aliases(env)` counts how many are set; :665 `env_alias_count = count_model_aliases(_child_env())` (Tier-2 topology decision at Wave 0).
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/swarm/transports/stub.py:66 `_DEFAULT_MODEL_ID = "stub-model-00"` (test stub only, unrelated).
- Per-process `claude -p --model <x>` launch paths:
  - /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/pipeline/process.py:92 `model: str = ""` ctor arg, :109 stored, :141 `"claude"` cmd start, :163-164 `if self.model: cmd.extend(["--model", self.model])`. Used by pipeline executor and reflect. An empty model omits `--model`.
  - /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/reflect/runner.py:496-506 builds the argv string for the restricted reviewer profile, `--model {config.model}` appended last when set. Config check at src/superclaude/cli/reflect/config.py:298 ("non-empty required").
  - /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/pipeline/executor.py mentions `claude -p` subprocess steps; it does not set `--model` itself (model comes from PipelineConfig/ClaudeProcess).
  - /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/hooks/session-name.sh:145 only comments on a pipeline's `claude -p` inheriting env; it sets no model.
  - ccsession-tag has no `claude -p --model` code of its own.
- Swarm, eval, review CLIs: no `--model` flag construction found (grep `"--model"` / `--model[ =]` in src/superclaude/*.py hit only the three files above plus a comment in local-gateway-alias-proxy.py:197).

## 4. ccsession plumbing

Launcher exports (tier mode only), /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/ccsession lines 1105-1117:
- Line 1113 `_usable_tiers=... python3 "$CCSESSION_MODELS" tiers ...` (models.py `tiers` command lists tier names the owner may use).
- :1115 tier1a usable -> `ANTHROPIC_DEFAULT_OPUS_MODEL='claude-gw-tier1a[1m]'`
- :1116 tier1b usable -> `ANTHROPIC_DEFAULT_SONNET_MODEL='claude-gw-tier1b[1m]'`
- :1117 tier2 usable -> `ANTHROPIC_DEFAULT_HAIKU_MODEL='claude-gw-tier2[1m]'`
- A tier not usable, or an unreadable list, leaves the inherited variable alone. Tier2b, tier3 etc. are not mapped to an alias; they are reachable only by their `claude-gw-tier2b` id (as the issue-worker-t3 pin does).

Named id creation:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1-27 docstring. Claude Code's picker only shows gateway ids that start with "claude" or "anthropic"; the proxy rewrites each NON-claude upstream id to `claude-gw-<sanitized>` on GET /v1/models, and swaps the alias back to the real id on POST /v1/messages (:98 `alias_to_real`, :679 strips a `[1m]` suffix, :687 handles `claude-gw-` ids). Real claude ids pass untouched. TIER_PREFIX = "claude-gw-tier" (:148). Tier mode: tier and named-model aliases share failover (docstring :17-20).
- Sanitizer: proxy `sanitize(rid)` at :196-198 delegates to models.py `gateway_alias` at /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/models.py:336-338:
  `"claude-gw-" + re.sub(r"[^A-Za-z0-9.]+", "-", model).strip("-").lower()`
- `is_native_model` (models.py:341-343): ids starting with `claude` or `anthropic` are native, keep their own id, get NO alias. `assign_aliases` (361-378) adds `-2`, `-3` on collisions.

Exact ids (applying the sanitizer, read from the function, not run):
| real model | picker id |
|---|---|
| muse-wonder-1.0 | claude-gw-muse-wonder-1.0 |
| gpt-6.1-sol | claude-gw-gpt-6.1-sol |
| muse-ember-1.0 | claude-gw-muse-ember-1.0 |
| claude-sonnet-5-5 | claude-sonnet-5-5 (native, no alias) |
| claude-haiku-5-5 | claude-haiku-5-5 (native, no alias) |
| Qwen3.8-max | claude-gw-qwen3.8-max (lowercased) |
| glm-5.3 | claude-gw-glm-5.3 |
Caveat: whether the live gateway actually serves each model, and whether a collision suffix applies, depends on the upstream model list and ccsession-models.json at run time (UNVERIFIED here).

## 5. Review engine

Files: /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/data/review-tiers.default.json (version 1.2.0, schema review-tiers/1) and /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/data/review-panel.wonsol.json (template_id wonsol).
- Tiers (alias -> ordered model list): tier1a [claude-opus-5-5, claude-sonnet-5-5]; tier1b [claude-sonnet-5-5, gpt-6.1-sol, muse-wonder-full-1.0]; tier2 [gpt-6.1-sol, glm-5.3, grok-4.7, Qwen3.8-max, muse-wonder-1.0, muse-spark-1.3]; tier2b [gpt-6.1-terra, glm-5.3, Qwen3.8-max, muse-wonder-1.0]; tier3 [glm-5.3, Qwen3.8-max]; tier4 [gpt-6-luna, claude-haiku-5-5, grok-4.7]; tier5a alias `review-seat-5a` [muse-wonder-1.0, claude-sonnet-5-5]; tier5b `review-seat-5b` [gpt-6.1-sol]; tier5c `review-seat-5c` [muse-ember-1.0]. Tier1a..tier4 aliases are `claude-gw-tierN[1m]`; tier5x are `review-seat-*` labels, not launcher ids.
- Environments: `gateway` has `"available": "all"`, `"stand_ins": {}`, `"launch": {}` with the note "dispatch mechanism per model not defined yet". `anthropic-only` has available = 4 claude ids, stand_ins to haiku, and `launch` = {opus-5-5: "opus", sonnet-5-5: "sonnet", haiku-5-5: "haiku", fable-5-1: "fable"}.
- wonsol panel: 3 slots, t5a (tier5a, fixed), t5b (tier5b, random), t5c (tier5c, random); `distinct_across_slots: true`, `apply_to: ["first"]`. Description says provisional by owner order.
- Code: /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/panel.py: :26 `TIERS_SCHEMA`; :72 `_REFLECT_LAUNCH = ("sonnet","opus","haiku")`; :153-155 reflect validation rejects a launch value outside that set; :340-372 validates `stand_ins` and `launch` (launch must map model-id strings to launcher strings); :495 default tiers file loaded via `_default("review-tiers.default.json")`; :615 `launch = environment.get("launch", {})`; :699 each resolved seat gets `"launch": launch.get(picked["model"])`. Telemetry records ("resolved","launch","observed") at cli/review/telemetry.py:49.
- Meaning of the empty `launch` map in `gateway`: `launch.get(model)` returns `None` for every model, so each resolved seat carries `launch: null`. The engine knows WHICH model was picked but has no launcher string to run it with. For non-reflect panels (wonsol) a null launch passes validation; for a reflect panel, :153 requires launch in (sonnet, opus, haiku), so a reflect panel in the `gateway` environment would be rejected. Nothing in the engine maps a picked non-Claude model to an Agent-tool `model` value; that is the gap the note names.

## 6. Claude Code docs (WebFetch of https://code.claude.com/docs/en/sub-agents, fetched 2026-11-27)
Only the first 100000 of 114792 characters were read; the model sections were inside that part.
- Agent tool per-invocation `model` parameter. Quote: "The per-invocation `model` parameter, which Claude can pass when it starts the subagent. On an Agent tool call, the parameter takes a model alias, not a full model ID or `inherit`." Aliases on the page: `sonnet`, `opus`, `haiku`, `fable`.
- Subagent frontmatter `model` field, under "Choose a model": "Model alias: `sonnet`, `opus`, `haiku`, or `fable`"; "Full model ID: a value the `--model` flag accepts, such as `claude-opus-5-5` or `claude-sonnet-5`"; "`inherit`: the main conversation's model, or the spawning subagent's model for a nested subagent".
- Precedence: the per-invocation parameter normally overrides the frontmatter field. With `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` on, Claude Code "ignores the `model` field in subagent definitions, and Claude can't pass a model when it starts a subagent."
- The Task tool was renamed Agent in 2.1.63; `Task(...)` still works as an alias.
- Implication for this repo (inference): frontmatter can carry a full or gateway id (the 3 issue-worker pins already do), but a dispatch-time Agent call can pass only an alias. The policy test forbids anything but aliases/inherit/pins in frontmatter, so a named id such as `claude-gw-glm-5.3` needs a policy test change.
