## Accuracy check for #1188

**Verdict:** out_of_date

Checked against `origin/integration` at 55fb2a574, and the pull requests merged since the issue was opened (5: #1190 to #1194, list truncated: no).

The core request is still valid (six agents with no caller). The surrounding facts changed: the #572 phases the issue waits for have landed, and the mention lists and pins it names have moved.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Nine agents have no caller ... The #572 plan removes three of them (rf-task-executor, rf-task-builder, rf-team-lead)" | changed: the three are already removed | #1192, #1193, #1194; `git ls-tree origin/integration` finds no `agents/rf-task-executor.md`, `rf-task-builder.md` or `rf-team-lead.md`. |
| 2 | "Land after #572 Tasks 3 to 5, which edit rf-assembler and rf-task-researcher; build on the merged result." | changed: precondition met | #1192 edited rf-assembler and rf-task-researcher; #1193 edited rf-task-researcher; #1194 edited rf-analyst, rf-assembler, rf-qa, rf-task-researcher. |
| 3 | "Six agents have no caller" (callers search over commands, skills, core, hooks, cli) | still true | `git grep -w` of the six names over `src/superclaude/{commands,skills,core,hooks,cli}` and `plugins/superclaude/{commands,skills}` on origin/integration returns no hit. |
| 4 | business-panel-experts, frontend-architect, learning-guide: "plugin copy, frontmatter policy test, install test" | still true | Files exist at `src/superclaude/agents/` and `plugins/superclaude/agents/`. `tests/agents/test_agent_frontmatter_policy.py` lines 25, 28, 29 (name lists) and 256, 267, 276 (`_BODY_SHA256`). `tests/unit/test_cli_install.py` lines 57, 60, 354 to 356 (file-name listings). |
| 5 | rf-analyst: "about 23 mentions: other rf agents, agent_template_analysis.md and others" | changed | A fresh `git grep -l -w` over src, plugins, tests, docs finds rf-analyst/rf-assembler/rf-task-researcher names in about 40 files, in more places than the issue lists: `src/superclaude/templates/modularization-template-review/*` (13 files), `src/superclaude/templates/workflow/01_*, 02_*, 03_*`, `tests/audit/test_dnsp_*.py` (4 files), `src/superclaude/agents/rf-qa.md:146` (names rf-analyst), `docs/user-guide/agents.md` (30 hits), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/developer-guide/review-severity-rule.md`, `tests/skills/fixtures/review_severity_cap_edits.yaml`. Several of these were edited by #1192 to #1194. |
| 6 | rf-assembler: "templates agent_template_worker.md, skill_template.md, tests" | changed (wider) | `agent_template_worker.md` (7 hits), `skill_template.md` (20 hits), frontmatter policy test (line 288), plus `rf-analyst`-named templates above. |
| 7 | rf-task-researcher: "last agent with `memory: project` after #572 Task 4" | still true | `tests/agents/test_agent_frontmatter_policy.py:47` `_MEMORY_PROJECT = frozenset({"rf-task-researcher"})`; lines 175 to 176 enforce it. Removing the agent leaves `_MEMORY_PROJECT` empty (the issue's step 4 covers this). `_RF_WITHOUT_SKILL` at line 52 also names rf-analyst. |
| 8 | "remove the `_BODY_SHA256` entries and refresh the pins of edited agents" | still true, pins moved | Pins still present for the six (lines 256, 267, 276, 287, 288, 291). Pins for rf-qa and others were refreshed by #1190 and #1194, so refresh against today's file text, not the old one. |
| 9 | "Change the six rows on the dispositions page from 'proposed removal' to 'removed' and update the count line." | changed | `docs/developer-guide/agent-dispositions.md:3` still says 54 agent files, and the three rows for rf-task-executor, rf-task-builder, rf-team-lead (lines 61, 62, 64) still say "remove" with the files gone. The page was not updated by #1192 to #1194; the count and those rows are stale and need fixing in the same change. Line 9 and 14 still describe the six as awaiting an owner decision. |
| 10 | Test plan grep over `src plugins tests` "prints only the dispositions page and history records" | changed | The grep scope omits `docs/`. `docs/user-guide/agents.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` also name the agents, so the pass condition should add `docs` or state that they are in scope. The dispositions page lives under `docs/`, not `src`, so it would not appear in that grep either. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1190 | Drop removed tech-research stage from rf-qa (phase 2) | `src/superclaude/agents/rf-qa.md`, `tests/agents/test_agent_frontmatter_policy.py` | Refreshed rf-qa pin; rf-qa still names rf-analyst at line 146, which must be rewritten when rf-analyst goes. |
| #1191 | Add read-only SLO verb | `src/superclaude/cli/issue_watch/*`, docs/designs | No effect. |
| #1192 | Remove rf-task-executor (phase 3) | `agents/{rf-assembler,rf-task-researcher}.md`, `install_retired_data.py`, `agent_template_worker.md`, policy test, install tests | Precondition met; adds `install_retired_data.py` and `tests/cli/test_install_retired_files.py` as places a removal must be registered. |
| #1193 | Remove rf-task-builder (phase 4) | `agents/rf-task-researcher.md`, `agent_template_{analysis,worker}.md`, `skill_template.md`, `03_component_authoring_template.md`, `tests/audit/test_hidden_input_guard.py` | Precondition met; edited templates that mention the six. |
| #1194 | Remove rf-team-lead (phase 5) | `agents/{rf-analyst,rf-assembler,rf-qa,rf-qa-qualitative,rf-task-researcher}.md`, `modularization-template-review/*`, `tests/audit/test_dnsp_all_agents_fail_bypass.py`, `review-severity-rule.md`, `install_retired_data.py`, `CHANGELOG.md` | Precondition met; refreshed pins and mentions. It also shows the removal pattern: add the removed names to `src/superclaude/cli/install_retired_data.py` and `tests/cli/test_install_retired_files.py` (not in the issue's fix approach). |

<!-- sc:issue:accuracy-check -->
