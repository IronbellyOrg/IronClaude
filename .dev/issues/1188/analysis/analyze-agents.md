# Analyze: agents removal scope (issue 1188)

Scope: `src/superclaude/agents/`, `plugins/superclaude/agents/`, templates, tests, docs on origin/integration 55fb2a574. Method: git grep and file reads (codegraph not used; text-only references). Depth: standard, not deep (a read-only name-reference survey).

## Files to delete

- `src/superclaude/agents/{business-panel-experts,frontend-architect,learning-guide,rf-analyst,rf-assembler,rf-task-researcher}.md`
- `plugins/superclaude/agents/{business-panel-experts,frontend-architect,learning-guide}.md` (no plugin copy for the three rf agents)

## Callers

No hit for any of the six in `src/superclaude/{commands,skills,core,hooks,cli}` or `plugins/superclaude/{commands,skills}`. The no-caller claim holds.

## Mentions to update (per `git grep -c -w`)

| Area | Files |
|---|---|
| Agents | `rf-qa.md` (line 146 names rf-analyst as parallel peer), `rf-analyst/rf-assembler/rf-task-researcher` self-mentions go with the files |
| Templates | `templates/documents/agent_template_analysis.md` (60 hits), `agent_template_worker.md` (7), `skill_template.md` (20), `templates/workflow/01_*` (9), `02_*` (10), `03_component_authoring_template.md` (1), `templates/modularization-template-review/` INDEX plus 12 report templates |
| Tests | `tests/agents/test_agent_frontmatter_policy.py` (name lists lines 25-29, `_MEMORY_PROJECT` line 47, `_RF_WITHOUT_SKILL` line 52, `_BODY_SHA256` 256-291), `tests/unit/test_cli_install.py` (lines 57-64, 354-356), `tests/audit/test_dnsp_{all_agents_fail_bypass,dedup_collapse,does_not_serialize_cohort,twice_exhaust}.py`, `tests/skills/fixtures/review_severity_cap_edits.yaml` |
| Docs | `docs/user-guide/agents.md` (30), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (4), `docs/developer-guide/review-severity-rule.md` (1), `docs/developer-guide/agent-dispositions.md`, `docs/releases/v6.1.0.md` (history, leave) , `docs/testing/*/c-e2e-transcript.txt` (history, leave) |

## Gaps in the issue's fix approach

1. Retired-file registration: #1192 to #1194 added each removed agent to `src/superclaude/cli/install_retired_data.py` and `tests/cli/test_install_retired_files.py`; the six need the same, or `superclaude install` leaves the old files in `~/.claude/agents/`.
2. `CHANGELOG.md` entries (done in each prior phase).
3. Dispositions page: count line (54) is already stale (three files gone), and three rows still say remove.
4. Test-plan grep omits `docs/`.
5. The `tests/audit/test_dnsp_*` tests name the agents as fixtures; they must be checked for whether the names are only sample data or load real files.
6. `_MEMORY_PROJECT` becomes an empty frozenset; the test at line 175 still works with it.

## Risk

Low behaviour risk; pin and listing tests are the main failure surface. Run `uv run pytest tests/agents tests/unit tests/skills tests/audit tests/cli -q`, `make sync-dev`, `make verify-sync`.
