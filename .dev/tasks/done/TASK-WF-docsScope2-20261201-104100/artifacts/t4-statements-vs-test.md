# Task 4: each statement of the rewritten guide paragraph, next to the test line or file that supports it

Paragraph: `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414`. Test file: `tests/skills/test_model_alias_policy.py` (read 2026-12-01).

| Statement in the paragraph | Support |
|---|---|
| the `model:` field is optional for skills and commands | `test_frontmatter_model_is_an_alias_when_present` skips a file with no `model:` line (`:178-179`) |
| every agent file under `src/superclaude/agents/` must state one | `test_every_agent_has_an_explicit_model_outcome` (`:186-198`) |
| an agent may name `opus`, `sonnet`, `haiku` or `inherit` | `ALIASES` (`:24`), applied by `_model_allowed` (`:157-158`) |
| an agent may name a ccsession tier picker ID or the picker ID of any non-image gateway model | `_gateway_id_allowed` (`:95-103`), applied by `_model_allowed` (`:159-161`) |
| the 12 agents that once said `sonnet` name a tier picker ID | not a test rule: the agent files' `model:` lines (`./t1-tier1b-files.txt`, `./t1-model-lines.txt`); the test requires it only for `audit-scanner` (`:351`), as the paragraph says |
| the six issue workers and judges and the two `opus` exceptions are allow-listed with exact pins | `ISSUE_WORKER_PINS` (`:29-38`) and `OWNER_MODEL_PINS` (`:41-44`), applied by `_model_allowed` (`:153-156`) |
| each plugin agent copy must carry its source's `model:` line | `test_plugin_agent_copies_carry_their_sources_model_line` (`:202`) |
