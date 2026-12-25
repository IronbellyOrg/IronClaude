# Batch 16 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 16

Shared evidence used by several profiles (checked once, cited by short name below):

- **Install pin**: `tests/unit/test_cli_install.py:297-342` lists every template file by name; `test_package_resource_class_present` (`:847-849`) fails if one is missing.
- **Copy by folder**: `Makefile:164-169` (`make sync-dev`) and `src/superclaude/cli/install_templates.py:32-49` copy the whole `src/superclaude/templates/` tree to `.claude/templates/` and `~/.claude/templates/`. Every file here ships to every user regardless of filename references.
- **task-builder is gone**: `src/superclaude/rules/core/ib_agent_core.md:460` says "The interactive builders (`/taskbuilder`, `/task-builder`) were removed in 6.1.0". `src/superclaude/cli/install_retired_data.py:98` lists `task-builder` as retired. Glob `{src/superclaude,.claude,plugins/superclaude}/skills/{task-builder,task,skill-eval}/SKILL.md` returned 0 files.
- **Known-stale admission**: `docs/releases/v6.1.0.md:152` says the `modularization-template-review` set "still describe[s] the task-file flow".
- **No live consumer of the folder**: grep `modularization-template-review` in `src/superclaude` outside `templates/` returned 0 hits. In docs it appears only at `docs/developer-guide/technical-architecture.md:61` (a directory tree) and `docs/releases/v6.1.0.md:152`.
- **CI**: grep `templates/|task-builder|rf:project` in `.github/` returned 0 hits. `pyproject.toml` has no `templates` line.
- **Cap-edit fixture**: `tests/skills/fixtures/review_severity_cap_edits.yaml` rows name some templates as edit targets; `tests/skills/test_review_severity_rule.py:263,290-292` reads every row's file.

## Profiles

### `src/superclaude/templates/modularization-template-review/qa-research-gap_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in report scaffold (status "draft") for the "gap detection" reviewer of the `/task-builder` research quality gate: verdict, items reviewed, gap table, computed confidence block. |
| **Nature** | doc (report template, shipped to users) |
| **References** | Grep `qa-research-gap_report_template` in src, tests, scripts, plugins, .github, docs guides: `INDEX.md:29` (catalog row), install pin `tests/unit/test_cli_install.py:325`, cap-edit fixture `tests/skills/fixtures/review_severity_cap_edits.yaml:201` (row C-030, line 103 of the template). No skill, agent, command or CLI module names it. |
| **CI/CD usage** | None directly. The two tests above run in CI; no workflow or Makefile target names the file (shared evidence). |
| **Superseded by / duplicates** | No superseding file found. It is one of 6 sibling specialisations of `qa-lens_report_template.md` (own line 22). |
| **Risk notes** | Removing it fails `test_cli_install.py` (pin) and `test_review_severity_rule.py` (row C-030) until both are edited. No runtime impact: nothing loads it. |
| **Recommendation** | FLAG — STALE + BROKEN REFS — its only consumer, the task-builder skill, was removed in 6.1.0, yet the file still ships to every user. Action: one owner decision for the whole folder (27 files): remove it together with the install-pin rows `test_cli_install.py:306-333` and the fixture rows `review_severity_cap_edits.yaml:145-225`, or keep it out of the installed set. Evidence that settles it: the owner's word on whether the "set aside for review" (`INDEX.md:3`) is still pending. |
| **Verification notes** | Read all 153 lines. Verified claims: (1) `spec_path: .claude/skills/task-builder/SKILL.md:795-826` (line 23) is FALSE, file absent. (2) `related_docs: .claude/templates/reports/qa-lens_report_template.md` (line 25) is FALSE, `INDEX.md:5` says that folder was removed. (3) `parent_doc: templates/INDEX.md` (line 19) is FALSE, no `src/superclaude/templates/INDEX.md`. (4) "rf-qa.md:471-521 Confidence Gate Protocol" (line 93) is TRUE, heading at `src/superclaude/agents/rf-qa.md:486`. (5) `template_schema_doc` target `03_component_authoring_template.md` exists. Line 103 reads `/ 3`, matching fixture row C-030. |

### `src/superclaude/templates/modularization-template-review/qa-source-fidelity_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in report scaffold (status "draft") for a `/task` "fidelity gate": checks whether an assembled output preserves its source documents across four dimensions. |
| **Nature** | doc (report template, shipped to users) |
| **References** | Grep `qa-source-fidelity_template`: `INDEX.md:30`, siblings `qa-consolidated-findings_template.md:70` and `qa-cross-source-contradictions_template.md:65`, install pin `test_cli_install.py:326`, cap-edit fixture `review_severity_cap_edits.yaml:209` (row C-031). No live primitive names it. |
| **CI/CD usage** | None directly (shared evidence); covered by the two tests above. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install pin and fixture row C-031 until edited. No runtime impact. |
| **Recommendation** | FLAG — STALE + BROKEN REFS — it cites a `/task` skill file that does not exist; same folder-level decision as the first profile. |
| **Verification notes** | Read lines 1-90 (frontmatter and authoring block); the scaffold body below line 90 was not read. Verified: `related_docs: .claude/skills/task/SKILL.md` (line 24) is FALSE (glob 0; only `src/superclaude/commands/task.md` exists). `parent_doc: templates/INDEX.md` FALSE. The sibling it names, `qa-cross-source-contradictions_template.md`, exists. |

### `src/superclaude/templates/modularization-template-review/qa-task-research-alignment_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in report scaffold (status "draft") for a `/task-builder` check that every research finding has a matching task item and no task item is invented. |
| **Nature** | doc (report template, shipped to users) |
| **References** | Grep `qa-task-research-alignment_report_template`: `INDEX.md:31` and install pin `test_cli_install.py:327` only. No fixture row, no live primitive. |
| **CI/CD usage** | None directly; the install pin test runs in CI. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails only the install pin until its row is edited. |
| **Recommendation** | FLAG — STALE + BROKEN REFS — consumer skill removed in 6.1.0; same folder-level decision. |
| **Verification notes** | Read lines 1-80. Verified: `spec_path: .claude/skills/task-builder/SKILL.md:1422-1466` (line 22) FALSE (file absent); `related_docs` line 24 (`.claude/templates/reports/...`) FALSE; `consumers: task-builder # status: confirmed` (line 49) FALSE today. |

### `src/superclaude/templates/modularization-template-review/qa-task-validation-b2_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in report scaffold (status "draft") for a `/task-builder` check that each task checklist item is self-contained. |
| **Nature** | doc (report template, shipped to users) |
| **References** | Grep `qa-task-validation-b2_report_template`: `INDEX.md:32`, sibling `qa-task-validation-structure_report_template.md:71`, install pin `test_cli_install.py:328`, fixture `review_severity_cap_edits.yaml:217` (row C-032). No live primitive. |
| **CI/CD usage** | None directly; two tests read it in CI. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install pin and fixture row C-032 until edited. |
| **Recommendation** | FLAG — STALE + BROKEN REFS — consumer skill removed; same folder-level decision. |
| **Verification notes** | Read lines 1-80. Verified: `spec_path` (line 23) and both `related_docs` (lines 25-26) point at absent files; `depends_on: qa-lens_report_template.md` exists in the same folder. |

### `src/superclaude/templates/modularization-template-review/qa-task-validation-structure_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in report scaffold (status "draft") for a `/task-builder` check of task-file frontmatter, required sections and phase ordering. |
| **Nature** | doc (report template, shipped to users) |
| **References** | Grep `qa-task-validation-structure_report_template`: `INDEX.md:33`, install pin `test_cli_install.py:329`, fixture `review_severity_cap_edits.yaml:225` (row C-033). No live primitive. |
| **CI/CD usage** | None directly; two tests read it in CI. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install pin and fixture row C-033 until edited. |
| **Recommendation** | FLAG — STALE + BROKEN REFS — consumer skill removed; same folder-level decision. |
| **Verification notes** | Read lines 1-80. Verified: `spec_path` (line 23) and `related_docs` (lines 25-26) point at absent files. The "TB-Add" checks it names do exist in `src/superclaude/agents/rf-qa.md:339-349`, so the vocabulary is live while the consumer is not. |

### `src/superclaude/templates/modularization-template-review/research-notes_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in scaffold (status "draft") for the 7-section "research notes" file the task-builder wrote before starting researchers. |
| **Nature** | doc (report template, shipped to users) |
| **References** | Grep `research-notes_template`: `INDEX.md:34` and install pin `test_cli_install.py:330` only. |
| **CI/CD usage** | None directly; the install pin test runs in CI. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails only the install pin until edited. |
| **Recommendation** | FLAG — STALE + BROKEN REFS — consumer skill removed; same folder-level decision. |
| **Verification notes** | Read lines 1-100. Verified: `spec_path: .claude/skills/task-builder/SKILL.md:410-450` (line 22) FALSE; the two sibling templates it names (`codebase-research_template.md`, `web-research_template.md`) exist; `parent_doc: templates/INDEX.md` FALSE. |

### `src/superclaude/templates/modularization-template-review/synthetic-dnsp-finding.contract`

| Field | Value |
|-------|-------|
| **What it does** | A "do not paraphrase" copy of the fixed wording a coordinator must emit when a review sub-agent fails twice (a "synthetic finding"): 7 fields, fixed literals, rejection codes. |
| **Nature** | doc (contract text, shipped to users) |
| **References** | Grep `synthetic-dnsp-finding`: `INDEX.md:37,40` and install pin `test_cli_install.py:331` only. The concept `synthetic-dnsp` is live in `src/superclaude/agents/rf-qa.md:75,83,86`, `rf-qa-qualitative.md:76,84` and five tests under `tests/audit/` (for example `test_dnsp_twice_exhaust.py:85`), but none of them opens this file. |
| **CI/CD usage** | None directly; the install pin test runs in CI. |
| **Superseded by / duplicates** | Declares itself a byte-exact copy of `.claude/skills/task-builder/SKILL.md:877-915`. That source is gone, so this file is now the only written copy of the contract; the tests hold their own literals. |
| **Risk notes** | Removal fails the install pin until edited, and loses the only prose copy of a contract the two rf-qa agents still describe. |
| **Recommendation** | FLAG — BROKEN REFS — the "byte-exact copy of" claim cannot be checked because the source file no longer exists. Action: if the folder is removed, first decide whether this contract moves next to its live users (the rf-qa agents), because unlike its 26 siblings its subject is still in use. |
| **Verification notes** | Read all 67 lines. Verified: source path on line 3 absent (glob 0); literal `source: "synthetic-dnsp"` matches `tests/audit/test_dnsp_twice_exhaust.py:85`; "Consumed by the merge step at task-builder SKILL.md A.8 / A.10" (line 52) is FALSE today. Byte-exactness NOT verified (no source to compare). |

### `src/superclaude/templates/modularization-template-review/track-scope-map_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Scaffold reproducing a 5-field text block that the "team-lead" agent printed per work track. The file itself says that agent was removed. |
| **Nature** | doc (report template, shipped to users) |
| **References** | Grep `track-scope-map_template`: `INDEX.md:35` (consumer column: "none (the team-lead agent that emitted it was removed)") and install pin `test_cli_install.py:332` only. |
| **CI/CD usage** | None directly; the install pin test runs in CI. |
| **Superseded by / duplicates** | No superseding file found; its subject no longer exists. |
| **Risk notes** | Removal fails only the install pin until edited. Nothing can use it. |
| **Recommendation** | FLAG — STALE — it documents the output of an agent that no longer exists, by its own description (lines 5, 47, 58). Strongest removal candidate in the folder; needs only the pin row `test_cli_install.py:332` and `INDEX.md:35` edited. Kept at FLAG rather than DELETE because the install pin is an active test reference. |
| **Verification notes** | Read lines 1-100. Verified: glob `src/superclaude/agents/*team-lead*` returns 0 files; grep `team-lead` in `src/superclaude/agents` finds only a message-recipient string (`rf-qa.md:477`, `rf-qa-qualitative.md:919`); `spec_path` (line 22) cites "removed team-lead agent prompt, lines 148-155", a source that cannot be opened. |

### `src/superclaude/templates/modularization-template-review/web-research_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in scaffold (status "draft") for the output file of a task-builder web research agent: findings table with source URL, relevance and how it was fetched. |
| **Nature** | doc (report template, shipped to users) |
| **References** | Grep `web-research_template`: `INDEX.md:36`, siblings `codebase-research_template.md:64` and `research-notes_template.md:66`, install pin `test_cli_install.py:333`. No live primitive. |
| **CI/CD usage** | None directly; the install pin test runs in CI. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails only the install pin until edited. |
| **Recommendation** | FLAG — STALE + BROKEN REFS — consumer skill removed; same folder-level decision. |
| **Verification notes** | Read lines 1-90. Verified: `spec_path: .claude/skills/task-builder/SKILL.md:930-971` (line 22) FALSE; `consumers: task-builder # status: confirmed` (line 48) FALSE today; sibling `codebase-research_template.md` exists. |

### `src/superclaude/templates/workflow/01_mdtm_template_generic_task__gfdoc.md`

| Field | Value |
|-------|-------|
| **What it does** | A long task-file template: part 1 is rules for whoever builds a task file, part 2 is the scaffold to copy. A variant of `01_mdtm_template_generic_task.md`. |
| **Nature** | doc (task template, shipped to users) |
| **References** | The Pass 1 note ("1 hit, the install pin") is WRONG. Grep `__gfdoc` in `src/superclaude`: `src/superclaude/rules/core/ib_agent_core.md:464` ("Use the template at `.claude/templates/workflow/01_mdtm_template_generic_task__gfdoc.md`") and `:850` (same, under "Option 2: Manual Creation"). Also install pin `test_cli_install.py:335`. |
| **CI/CD usage** | None directly; the install pin test runs in CI. The rules folder that names it is itself installed (`test_cli_install.py:1003`). |
| **Superseded by / duplicates** | Near-duplicate of `01_mdtm_template_generic_task.md` (identical frontmatter and section layout in the lines read). Which of the two is canonical is not settled: the rules file names this one, while `tests/skills/test_review_severity_rule.py:185` names the other. A question for Pass 3. |
| **Risk notes** | Removing it breaks the two instructions in `ib_agent_core.md` (manual task creation would point at a missing file) and the install pin. |
| **Recommendation** | KEEP — VERIFIED OK — the core rules file tells agents to use this exact template at two places. |
| **Verification notes** | Read lines 1-70 of the file (not the full body) and `ib_agent_core.md:452-473` and `:842-855`. Grep `__gfdoc` across `src/superclaude` outside `templates/`. Side note: those two rule lines give the project path `.claude/templates/...`, which exists only in a dev checkout after `make sync-dev`; the installed copy is `~/.claude/templates/...`. That is a defect in the rules file, not in this template. |

### `src/superclaude/templates/workflow/03_component_authoring_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Scaffold and authoring rules for "IronFlow component" files from a June 2026 plan to split skills into shared components with a registry. |
| **Nature** | doc (template, shipped to users) |
| **References** | Grep `03_component_authoring_template` in `src/superclaude`: 31 hits in 27 files, all inside `templates/`. 26 are the `template_schema_doc:` frontmatter line of the modularization-review templates (for example `qa-research-gap_report_template.md:34`); 1 is this file. Install pin `test_cli_install.py:337`. No skill, agent, command or rule names it. |
| **CI/CD usage** | None directly; the install pin test runs in CI. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install pin and leaves a dangling `template_schema_doc` line in 26 sibling templates (themselves flagged above). |
| **Recommendation** | FLAG — STALE + BROKEN REFS — it describes a component system that is not in this repository. Action: decide it together with the `modularization-template-review` folder, since those files are its only referrers. Evidence that settles it: whether the "IronFlow" component and registry work is still planned. |
| **Verification notes** | Read lines 1-110 and the heading outline of the rest (grep of `##` lines, 283+ lines). Claims checked: (1) "registry at `ironflow/registry/registry.json`" (line 108) FALSE, glob `ironflow/**/registry.json` 0 files. (2) "Authoritative sources: `.dev/plans/RATIFICATION-component-template-20260610.md`" (line 20) not found by Glob (hidden folder, so the negative is not fully conclusive). (3) consumers `skill-creator`, `agent-creator` (lines 13-14): no such skills in `src/superclaude/skills` (glob 0). (4) "bake-time = task-builder resolves it" (line 65): task-builder removed in 6.1.0. (5) Rule I requires the `if-` / `/if:` naming; this repository's primitives use `rf-` and `/sc:` names. |

### `src/superclaude/templates/workflow/03_project_plan_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Project-tracking document template (goal, phases, execution log) "created and maintained by the team lead throughout the `/rf:project` lifecycle". |
| **Nature** | doc (template, shipped to users) |
| **References** | Install pin `test_cli_install.py:337`. `tests/commands/test_workflow_command.py:73` asserts the `/sc:workflow` skill does NOT mention it. `06_architecture_proposal_template.md:9` refers to "template 03". No skill, agent, command or rule names it (grep `project_plan_template` in `src/superclaude` outside `templates/`: 0). |
| **CI/CD usage** | None directly; the two tests above run in CI. |
| **Superseded by / duplicates** | For planned work the current path is `/sc:workflow` with `00_mdtm_template_simple_task.md` (`test_workflow_command.py:72`). Not a like-for-like successor. |
| **Risk notes** | Removal fails the install pin until edited. `test_workflow_command.py:73` keeps passing. |
| **Recommendation** | FLAG — STALE — it serves a `/rf:project` pipeline that has no command or skill here. Action: remove templates 03 (project plan), 04, 05 and 06 together with pin rows `test_cli_install.py:337-339`, or name the command that is meant to use them. |
| **Verification notes** | Read lines 1-80. Grep `rf:project` in `src/superclaude`: only these four templates (the other `/rf:` hits in `rules/` are `/rf:task`, `/rf:taskbuilder`, `/rf:opinion`). Glob `src/superclaude/commands/project.md` and `skills/*project*/SKILL.md`: 0. "Maintained by the team lead": no team-lead agent exists (glob 0). |

### `src/superclaude/templates/workflow/04_feature_brief_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Feature brief template (problem, solution, goals, scope) "produced during Phase 0 of the `/rf:project` pipeline". |
| **Nature** | doc (template, shipped to users) |
| **References** | Install pin `test_cli_install.py:338` only. Grep `feature_brief_template` in src outside templates, tests, scripts, plugins, docs guides: 0 other hits. |
| **CI/CD usage** | None directly; the install pin test runs in CI. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails only the install pin until edited. |
| **Recommendation** | FLAG — STALE — same missing `/rf:project` pipeline; decide with templates 03 (project plan), 05 and 06. |
| **Verification notes** | Read lines 1-60. Line 4 names `/rf:project` (no such command, see previous profile). Line 5 names its own path `.claude/templates/workflow/04_feature_brief_template.md`, which exists after `make sync-dev`. |

### `src/superclaude/templates/workflow/05_prd_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Product requirements document template (objectives, functional and non-functional requirements, user stories) for the `/rf:project` pipeline. |
| **Nature** | doc (template, shipped to users) |
| **References** | Install pin `test_cli_install.py:338` only. Grep `05_prd_template`: 0 other hits. |
| **CI/CD usage** | None directly; the install pin test runs in CI. |
| **Superseded by / duplicates** | A second requirements template ships at `src/superclaude/templates/documents/prd_template.md` (`test_cli_install.py:302`). Overlap not measured here; a Pass 3 question. |
| **Risk notes** | Removal fails only the install pin until edited. |
| **Recommendation** | FLAG — STALE — same missing `/rf:project` pipeline, and a possible duplicate of `documents/prd_template.md`. |
| **Verification notes** | Read lines 1-60. Line 4 names `/rf:project` (no such command). Confirmed the other requirements template exists by Glob. Did not diff the two. |

### `src/superclaude/templates/workflow/06_architecture_proposal_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Architecture proposal template (context, components, suggested phases) for the `/rf:project` pipeline; its last section is meant to drive the project plan template. |
| **Nature** | doc (template, shipped to users) |
| **References** | Install pin `test_cli_install.py:339` only. Grep `architecture_proposal_template`: 0 other hits. |
| **CI/CD usage** | None directly; the install pin test runs in CI. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails only the install pin until edited. |
| **Recommendation** | FLAG — STALE — same missing `/rf:project` pipeline; decide with templates 03 (project plan), 04 and 05. |
| **Verification notes** | Read lines 1-60. Lines 4 and 8-9 name `/rf:project` and "the team lead": neither exists (grep and glob above). |

### `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md`

| Field | Value |
|-------|-------|
| **What it does** | An older version of the generic task-file template, kept under a "99 ... old" name. |
| **Nature** | doc (template, shipped to users) |
| **References** | `tests/skills/test_issue_worker_agents.py:970` requires its path to be among the files a wording scanner covers. That scanner reads every `.md` under its folders by `rglob` (`:865-878`), so the file is only an example label. Install pin `test_cli_install.py:340`. No skill, agent, command or rule names it. |
| **CI/CD usage** | None directly; the two tests run in CI. |
| **Superseded by / duplicates** | Superseded by `01_mdtm_template_generic_task.md` and `01_mdtm_template_generic_task__gfdoc.md`: identical frontmatter (lines 1-44); the newer ones restructure the guidance into "PART 1 / PART 2". |
| **Risk notes** | Removal fails two tests until one line in each is edited (`test_issue_worker_agents.py:970` can name any other template; `test_cli_install.py:340`). No runtime impact. |
| **Recommendation** | FLAG — STALE — superseded and marked "old" by its own name, yet still installed for every user. Action: delete it and edit the two test lines. Not marked DELETE here because both tests are active references by exact path. |
| **Verification notes** | Read lines 1-60 (not the full body). Line 55 points workflow lookups at `.gfdoc/workflows/` and `.roo/workflows/`, folders of another product; the newer variant says `.claude/workflows/` (its line 70). Grep `generic_task_old` in src, tests, scripts, plugins, docs guides: only the two test hits. |

### `superclaude`

| Field | Value |
|-------|-------|
| **What it does** | A two-line shell script at the repository root that runs `uv run superclaude "$@"`. |
| **Nature** | script |
| **References** | None found. Grep `(^|[\s\`"'(])\./superclaude([\s\`"')]|$)|bash superclaude\b|sh superclaude\b` over Makefile, root `*.md`/`*.sh`/`*.toml`/`*.json`, `.pre-commit-config.yaml`, `scripts/`, `.github/`, `tests/`, `docs/`, `src/`, `plugins/`: 0 matches. Grep `\./superclaude` in `.claude/settings.json`: 0. |
| **CI/CD usage** | None: 0 hits in `.github/` and `Makefile` with the pattern above. Not in the wheel (`pyproject.toml:74-82` packages `src/` and `plugins/` only) and not in the source archive (`pyproject.toml:85-92`). |
| **Superseded by / duplicates** | Duplicates the real entry point `superclaude = "superclaude.cli.main:main"` (`pyproject.toml:66`). The guides tell people to type `uv run superclaude ...` directly (README.md 2 hits, `docs/user-guide/eval-pipeline.md` 32 hits). |
| **Risk notes** | Removal breaks only a person who types `./superclaude` by habit; a grep cannot see that. No test, build or CI impact. |
| **Recommendation** | DELETE — STALE — redundant wrapper with zero references and a working successor. Evidence: pattern and scope above, count 0. Dynamic loading ruled out: not under `src/superclaude/` (no install or sync-dev copy), not in `plugins/`, not a Python module or entry point, not a pytest file, not an eval suite. No CI use. Successor: `pyproject.toml:66`. |
| **Verification notes** | Read the whole file (2 lines). Checked: reference grep across the live tree, `.claude/settings.json`, packaging include lists in `pyproject.toml`, the entry point. Not checked: whether a root-file allowlist test exists that names it (the grep of `tests/` for `./superclaude` found none). |

### `tests/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Marks `tests/` as a Python package so test files can import each other. Also holds an old docstring and a version string. |
| **Nature** | test (package marker) |
| **References** | Needed by every `from tests....` import: `tests/conftest.py:13-15`, `scripts/ci_selection.py:53,1148`, `tests/asks/test_asks.py:22,29`, `tests/asks/test_decision_authority.py:51-53`, and more. Grep `tests\.__version__` in tests, src, scripts: 0. |
| **CI/CD usage** | Indirect: `scripts/ci_selection.py:53` (the CI test selector) imports `tests.ci_support`, which needs this file. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Deleting it breaks the cross-test imports above and the CI selector. Editing the docstring or dropping `__version__` is safe (nothing reads either). |
| **Recommendation** | KEEP — STALE (text only) — required as the package marker; its content is out of date. Small edit for a developer: replace the docstring and drop `__version__ = "0.4.0"`. |
| **Verification notes** | Read all 10 lines. Claims checked: "unit/" exists (`tests/unit/test_cli_install.py`), "integration/" exists (`tests/integration/test_pytest_plugin.py`), "fixtures/ - Shared test fixtures and helpers" is FALSE (glob `tests/fixtures/*`: 0 files). The docstring lists 3 folders while `docs/developer-guide/test-suite-and-ci.md:20` counts over 30. Product name "SuperClaude Framework Test Suite" is the upstream name. |

### `tests/asks/test_decision_authority.py`

| Field | Value |
|-------|-------|
| **What it does** | Tests that automated records can never close an open question in the decision ledger (the `superclaude asks` commands): a source-code check, random-transcript checks, and fold checks for every annotation kind. |
| **Nature** | test |
| **References** | Discovered by pytest (`tests/**/test_*.py`, `pyproject.toml:103-104`); listed in `tests/ci_support/timings.json:32`. Its targets exist: `src/superclaude/cli/asks/{commands,decision_commands,decision_fold,decision_ingest,decision_match,decision_record,decision_store,relay,store}.py` (glob confirmed, imports at lines 35-50). |
| **CI/CD usage** | Runs in the normal pytest lanes (timing entry at `timings.json:32`). No workflow names it directly. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it drops the guard on a safety rule (only two code paths may close a question, lines 70-75). |
| **Recommendation** | KEEP — VERIFIED OK — live test of existing code; the `ANNOTATION_BUILDERS` dictionary Pass 1 flagged is a complete, used lookup table. |
| **Wiring path** | Declaration: `ANNOTATION_BUILDERS = {...}` [`tests/asks/test_decision_authority.py:874`] → Registration: 5 keys, each an inline lambda at `:875`, `:884`, `:891`, `:904`, `:913`; each calls `envelope` (imported at `:63` from `tests/asks/test_decision_store.py`), and `:882` calls `build_event_id` (imported at `:41` from `superclaude/cli/asks/decision_record.py`). The key set is pinned to the product's own list `ANNOTATIONS` (`src/superclaude/cli/asks/decision_record.py:39`) by the assertion at `:924` → Invocation: `builder("hash_mismatch")` at `:926`; `ANNOTATION_BUILDERS[kind](reason)` at `:933`; `[k](r)` at `:942`; further calls at `:1003`, `:1005`, `:1014`, `:1033`, `:1046`. No link missing. |
| **Verification notes** | Read lines 1-75 and 800-949 (not the whole 1000+ line file). Checked: every import target exists (glob of `src/superclaude/cli/asks/*.py`); `tests/asks/__init__.py` exists so the `tests.asks` imports resolve; all 5 keys equal `ANNOTATIONS` at `decision_record.py:39`; grep `ANNOTATION_BUILDERS` in src, tests, scripts finds only this file (a test-local table, as intended). |

### `tests/audit-trail/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty file marking `tests/audit-trail/` as a package. |
| **Nature** | test (package marker) |
| **References** | Loaded by pytest convention only. No import of the package exists: the folder name has a hyphen, so `import tests.audit-trail` cannot be written (`tests/audit-trail/test_audit_writer.py:22` says so). |
| **CI/CD usage** | Indirect: it affects the module name pytest gives `test_audit_writer.py` (listed in `tests/ci_support/timings.json:120`). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it alone changes how pytest names the test module (a bare `test_audit_writer` instead of a dotted name); harmless today, but untested here. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — part of a four-file island (see `audit_writer.py` below); decide all four together. |
| **Verification notes** | Read the file (empty). Checked the sibling test's own comment at line 22 and the timing entry. Did not run pytest to confirm the module naming. |

### `tests/audit-trail/audit_writer.py`

| Field | Value |
|-------|-------|
| **What it does** | A small class, `AuditWriter`, that appends one JSON line per test check (10 fixed fields: test id, spec reference, timestamp, verdict and so on). Its docstring says it is for "TurnLedger validation (FR-7.1)". |
| **Nature** | source code (test helper living under `tests/`) |
| **References** | Grep `audit_writer|AuditWriter|audit_trail|AuditTrailHelper` in src, tests, scripts, plugins, .github, docs guides: only `tests/audit-trail/conftest.py:14` and `tests/audit-trail/test_audit_writer.py:23-30`. Imported only by its own conftest and its own test. No production code path (CLI command, entry point, skill script, hook) reaches it. |
| **CI/CD usage** | Only through its own test (`tests/ci_support/timings.json:120`). |
| **Superseded by / duplicates** | No superseding file found. Grep `class TurnLedger|audit_trail|AuditWriter` in `src/`: 0, so no product-side audit writer either. |
| **Risk notes** | Removing it breaks only `conftest.py` and `test_audit_writer.py` in the same folder. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — a helper built so other tests could record audit lines, but no other test uses it. Action: delete the four files and the `timings.json:120` entry, or name the tests that should record through it. Evidence that settles it: whether the "TurnLedger validation" work it was built for still exists. |
| **Verification notes** | Read all 191 lines. Checked: reference grep above; `src/` has no `class TurnLedger` (the word appears 5 times in `src/superclaude/cli/pipeline/diagnostic_chain.py`, `trailing_gate.py` and one skill, as text only); the docstring's example `spec_ref` "executor.py:1183-1191" was not traced. |

### `tests/audit-trail/conftest.py`

| Field | Value |
|-------|-------|
| **What it does** | Provides a pytest fixture `audit_trail` (one shared `AuditWriter` per test session, plus a summary line at the end). |
| **Nature** | test (fixture file) |
| **References** | Loaded by pytest convention for files under `tests/audit-trail/` only. The fixture is used at `tests/audit-trail/test_audit_writer.py:197,235,276,328` and nowhere else (grep `audit_trail` across `tests/`). A conftest in this folder cannot serve tests in other folders. |
| **CI/CD usage** | Only through its own test. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it fails the 4 tests of `TestVerifiabilityProperties` (fixture not found). |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — the fixture is placed where only its own self-test can see it, so the "audit trail for other tests" purpose cannot work as placed; same island decision. |
| **Verification notes** | Read all 93 lines. Checked: fixture usage grep; line 12 puts the folder on `sys.path` so `from audit_writer import AuditWriter` (line 14) resolves; the output goes to a pytest temp folder (lines 76-77), so nothing reads the result afterwards. |

### `tests/audit-trail/test_audit_writer.py`

| Field | Value |
|-------|-------|
| **What it does** | 19 tests of `AuditWriter`: record format, timing, validation, file handling, and four "verifiability" properties. |
| **Nature** | test |
| **References** | Discovered by pytest (path and name match `pyproject.toml:103-104`); listed in `tests/ci_support/timings.json:120`; the folder is named in `docs/developer-guide/test-suite-and-ci.md:20`. No exclusion: grep `audit-trail` in `tests/ci_support/` outside `timings.json`: 0. |
| **CI/CD usage** | Runs in the normal pytest lanes. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | It passes and tests real behaviour of the helper, but the helper serves nothing else, so the test protects no product behaviour. `test_duration_ms_reflects_elapsed_time` (line 100) sleeps 50 ms and asserts on wall-clock time, a small flakiness risk. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — its import target exists and it runs, but it is the only user of the thing it tests; same island decision. |
| **Verification notes** | Read all 393 lines. Checked: it loads `audit_writer.py` by file path (lines 23-30), which exists; pytest discovery rules; no lane exclusion; the four property tests write to the `audit_trail` fixture, whose output is never read. |

### `tests/audit/fixtures/broken_registry.py`

| Field | Value |
|-------|-------|
| **What it does** | Sample Python file with two lookup tables, one of which deliberately points at a function that does not exist, meant as input for the wiring checker. |
| **Nature** | data (test fixture) |
| **References** | None found. Grep `broken_registry` in tests, src, scripts: only test method names (`tests/audit/test_wiring_gate.py:375`, `tests/audit/test_eval_wiring_multifile.py:239`), and both build their own file under `tmp_path` (`test_wiring_gate.py:377-386`). Grep `audit\.fixtures|audit/fixtures/(broken_registry|consumer|unwired_callable|valid_registry|syntax_error)` in src, tests, scripts, plugins, .github, docs guides: 0. |
| **CI/CD usage** | None. Not collected by pytest (name is not `test_*.py`). |
| **Superseded by / duplicates** | Superseded by the inline fixture in `test_wiring_gate.py:375-392`, which writes the same shape (`STEP_REGISTRY` with one missing function) into a temp folder. |
| **Risk notes** | None found for removal. Importing it would raise `NameError` (line 11), so nothing can be importing it. |
| **Recommendation** | DELETE — ORPHAN_PROVIDER — unused fixture with an inline successor. Evidence: patterns and scope above, count 0. Dynamic loading ruled out: the only folder-level loader, `FIXTURES` (`test_wiring_gate.py:43`), is used solely with the `project_with_providers` subfolder (`:341`, `:352`; likewise `test_wiring_analyzer.py:211,241,265,283`); grep `rglob|iterdir|\.glob\(` in `tests/audit/*.py` finds only `test_invariant_preservation_NFR_6_through_10.py`, which walks task folders, not this one. Not under `src/`, not an entry point, not an eval suite. |
| **Wiring path** | Declaration: `STEP_REGISTRY = {...}` [`tests/audit/fixtures/broken_registry.py:9`] → Registration: `"valid": valid_handler` [`:10`, defined `:4`]; `"broken": nonexistent_handler` [`:11`] MISSING on purpose (the fixture's point) → Invocation: MISSING. Declaration: `TASK_DISPATCH = {...}` [`:15`] → Registration: `"process": valid_handler` [`:16`] → Invocation: MISSING. Both invocations are missing by design, but the file itself is also never read by any test. |
| **Verification notes** | Read all 17 lines. Checked: reference greps above, every use of `FIXTURES` in `test_wiring_gate.py`, directory-walk patterns in `tests/audit/`, and the inline equivalent. Not checked: whether a whole-repository wiring scan is ever pointed at `tests/` by hand. |

### `tests/audit/fixtures/consumer.py`

| Field | Value |
|-------|-------|
| **What it does** | Sample Python file that constructs `WiredProcessor(callback=...)` from the sibling fixture `unwired_callable.py`, meant as the "this callback is connected" case for the wiring checker. |
| **Nature** | data (test fixture) |
| **References** | None found as a loaded file. Grep `consumer\.py` in `tests/audit`: `test_wiring_gate.py:273` (a file name written under `tmp_path`) and the docstring of `tests/audit/fixtures/unwired_callable.py:19`. The combined grep in the previous profile returned 0. |
| **CI/CD usage** | None. Not collected by pytest. |
| **Superseded by / duplicates** | Superseded by the inline pair in `test_wiring_gate.py:255-278` (a `runner.py` plus a `consumer.py` written to a temp folder). |
| **Risk notes** | None found for removal. Remove it together with `unwired_callable.py` (not in this batch), which it imports at line 3 and which mentions it at line 19. |
| **Recommendation** | DELETE — ORPHAN_PROVIDER — unused fixture with an inline successor; same loader evidence as `broken_registry.py` (0 hits, `FIXTURES` used only for `project_with_providers`, no directory walk, not under `src/`). |
| **Verification notes** | Read all 8 lines. Checked: the reference greps, the inline successor at `test_wiring_gate.py:255-278`, the `FIXTURES` uses. Not audited here: the three sibling flat fixtures `unwired_callable.py`, `valid_registry.py`, `syntax_error.py`, which the same greps suggest are equally unloaded. |

## Broken References Found

- [ ] `src/superclaude/templates/modularization-template-review/qa-research-gap_report_template.md:23,26` -> `.claude/skills/task-builder/SKILL.md` — skill removed in 6.1.0. Same missing target in `qa-task-research-alignment_report_template.md:22,25`, `qa-task-validation-b2_report_template.md:23,26`, `qa-task-validation-structure_report_template.md:23,26`, `research-notes_template.md:22,24`, `web-research_template.md:22,24`, `synthetic-dnsp-finding.contract:3`.
- [ ] `src/superclaude/templates/modularization-template-review/qa-source-fidelity_template.md:24` -> `.claude/skills/task/SKILL.md` — no `task` skill exists.
- [ ] `qa-research-gap_report_template.md:25` (also `qa-task-research-alignment_report_template.md:24`, `qa-task-validation-b2_report_template.md:25`, `qa-task-validation-structure_report_template.md:25`) -> `.claude/templates/reports/qa-lens_report_template.md` — folder removed per `INDEX.md:5`; the file now lives in `modularization-template-review/`.
- [ ] `parent_doc` line (19 or 20) of the 8 `_template.md` files in profiles 1-6, 8 and 9 -> `templates/INDEX.md` — no such file; the index is `modularization-template-review/INDEX.md`.
- [ ] `src/superclaude/templates/modularization-template-review/track-scope-map_template.md:22` -> "removed team-lead agent prompt, lines 148-155" — source no longer exists.
- [ ] `src/superclaude/templates/workflow/03_component_authoring_template.md:108` -> `ironflow/registry/registry.json` — not in the repository.
- [ ] `src/superclaude/templates/workflow/03_component_authoring_template.md:20` -> `.dev/plans/RATIFICATION-component-template-20260610.md` — not found by Glob.
- [ ] `src/superclaude/templates/workflow/03_project_plan_template.md:4`, `04_feature_brief_template.md:4`, `05_prd_template.md:4`, `06_architecture_proposal_template.md:4` -> `/rf:project` — no such command or skill.
- [ ] `tests/__init__.py:7` -> `tests/fixtures/` — folder does not exist.

## Remaining / Not Audited

- (none)

Limits of this audit: the long templates were read in their header and instruction parts, not to the last line (line ranges are given in each profile). No test was run. The two `.dev/plans` lookups used Glob on a hidden folder, so those negatives are less certain than the rest.

## Summary

- KEEP: 3 | MOVE: 0 | DELETE: 3 | FLAG: 19 | Broken references: 9
