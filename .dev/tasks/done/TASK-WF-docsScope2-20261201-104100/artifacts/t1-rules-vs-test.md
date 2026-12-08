# Task 1: each rule the paragraph credits to the test, next to the test line that enforces it

Paragraph: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68`. Test file: `tests/skills/test_model_alias_policy.py` (read 2026-12-01).

| Rule in the paragraph (enforced part) | Enforced by |
|---|---|
| the six issue workers and issue judges pin the exact picker ID of their row | `ISSUE_WORKER_PINS` (`:29-38`), applied by `_model_allowed` (`:153-154`) in `test_frontmatter_model_is_an_alias_when_present` (`:168-182`) |
| `auggie-reviewer` and `eval-suite-author` name `opus` | `OWNER_MODEL_PINS` (`:41-44`), applied by `_model_allowed` (`:155-156`) |
| `audit-scanner` names `claude-gw-tier1b` | `test_cleanup_audit_docs_match_the_audit_scanner_pin` (`:346-361`; its first assertion is `:351`, after Task 2 added six lines to the function) |
| every agent file states an explicit `model:` outcome | `test_every_agent_has_an_explicit_model_outcome` (`:186-198`) |
| skill and command files that have a `model:` line name an alias | `_model_allowed` (`:157-161`) returns true for a non-pinned file only when the value is in `ALIASES` (`:24`) or the file is an agent; `test_frontmatter_model_is_an_alias_when_present` walks skills and commands too (`:170-175`) |
| any other agent may name an alias, `inherit`, a known tier picker ID or the picker ID of any non-image gateway model | `_model_allowed` (`:157-161`) with `_gateway_id_allowed` (`:95-103`); `ALIASES` (`:24`) holds `inherit` |

The "true today, not enforced" part (the other 11 agents of the 12 name `claude-gw-tier1b`; the remaining agent files say `inherit`) has no test behind it except the `audit-scanner` line above; the evidence is the agent files' `model:` lines (`./t1-model-lines.txt`, `./t1-tier1b-files.txt`).
