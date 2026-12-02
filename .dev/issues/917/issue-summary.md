# Summary: #917 [FEATURE] Decide Skill

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/917
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 60 hours
- spec-route: brainstorm — complex issues hand off to `/sc:design`; here the spec already exists (the two spec comments on the issue, saved as `.dev/issues/917/decide-spec.md`), so the brainstorm and design steps are already done and the claim goes straight to the plan

## What the issue asks for

Build Decide, a skill plus a module of the review engine (`src/superclaude/cli/review/decide/`, reached as `superclaude review decide ...`, with a skill `sc-decide-protocol`, a command `/sc:decide` and five agent files). It produces decision packs a person who has not seen the work can decide from alone, the first time. A card is done only when a script gate and an independent blind-reader and grader gate both pass; seven authority labels stop an agent default from being reported as an owner decision. The issue also asks for model teams and evals: a role map names a model per role per configuration, and a `decide eval` subcommand compares configurations on fixed public inputs.

The blockers (#915, #916) are done, so the eval layer can now be planned. Nothing of Decide exists yet, and the plan has to work from the saved spec because the exemplar and counterexample files the test plan replays are missing from this machine.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `.dev/issues/917/decide-spec.md` | The full 16-section spec (the two issue comments), the source for the plan; section 15 lists open and answered decisions |
| `src/superclaude/cli/review/` | The engine Decide joins: `panel.py` and `panel_cmd.py` (`resolve`), `findings_v2.py` (`LENSES`, no `decide` yet), `verify_cmd.py` (private `_check`, the quote check to share), `ledger.py`, `manifest.py` |
| `src/superclaude/cli/review/data/review-tiers.default.json` | Tier file the role map resolves models through; already lists `glm-5.4` and `qwen4-max` |
| `src/superclaude/cli/main.py` | Where a command group is registered (`main.add_command(...)`) |
| `src/superclaude/cli/reflect/commands.py` | Exit codes 10, 11 and 2 already used, which is why Decide uses 20, 21, 22 |
| `src/superclaude/cli/sweep/` and `sc-sweep-protocol` | The pattern of a CLI command plus a skill that runs it |
| `src/superclaude/agents/` | Home of the five new `decide-*.md` agent files; each needs an explicit `model:` line (policy test) |
| `tests/skills/test_model_alias_policy.py` | Rules for `model:` lines, including the effort limits found for `glm-5.4` |
| `docs/reference/model-aliases.md` | The proven routes onto a named model (agent file, inherit, `CLAUDE_CODE_SUBAGENT_MODEL`) |
| Issue #549 (open) | Review-Panel Merged Efforts: the engine edits Decide needs are filed as sub-items here |

## Analysis

- `.dev/issues/917/analysis/analyze-decide.md`
