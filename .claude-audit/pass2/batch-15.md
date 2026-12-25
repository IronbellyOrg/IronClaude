# Batch 15 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 15

## Profiles

Shared evidence, cited by code in the profiles below (each was checked in this run):

- **E1 (install by folder copy)**: `src/superclaude/cli/install_templates.py:61` walks `src/superclaude/templates/` with `rglob("*")` and copies every file to `~/.claude/templates/`. `Makefile:164-169` (`make sync-dev`) and `Makefile:306-327` (`make verify-sync`) do the same for `.claude/templates/`. No file is loaded by name.
- **E2 (install pin)**: `tests/unit/test_cli_install.py:297-342` lists every template file, and `:847-857` asserts each is present. Removing a file fails that test until its baseline line is removed.
- **E3 (no live consumer)**: grep `modularization-template-review|templates/reports/` and grep `(analyst-|qa-|codebase-research|pipeline-complete|claim-evidence-matrix)[a-z0-9-]*(_report)?_template` over `src/ tests/ scripts/ plugins/ skills/ agents/ evals/ .github/` hit only the folder itself, `tests/unit/test_cli_install.py` and `tests/skills/fixtures/review_severity_cap_edits.yaml`. Hits in commands, skills, agents, core, hooks, cli: 0.
- **E4 (named consumers are gone)**:
  - Glob `src/superclaude/skills/{task,task-builder,persona-agent,skill-eval,roadmap}*/SKILL.md`: 0 files.
  - Glob `src/superclaude/skills/*task*/**`: only `sc-task-protocol`.
  - Glob `src/superclaude/agents/rf-*.md`: only `rf-qa.md` and `rf-qa-qualitative.md`.
  - Grep `_template|templates/` in those two agents: 0.
  - Glob `evals/**`: 0 files. Glob `plugins/superclaude/templates/**`: 0 files (no plugin copy).
  - `src/superclaude/templates/INDEX.md` (the `parent_doc: "templates/INDEX.md"` of every template): absent.
- **E5 (CI)**: grep `templates|modularization` in `Makefile`, `pyproject.toml`, `package.json`, `.pre-commit-config.yaml`, `.github/`. Hits: the Makefile sync lines above, `.pre-commit-config.yaml:147` (blocks staging `.claude/templates/`), and comments at `.github/workflows/test.yml:87` and `ci-trial.yml:54` naming the synced folder set. No single template file is named.
- **E6 (doc mentions)**: `docs/releases/v6.1.0.md:152` says the templates under `src/superclaude/templates/` "still describe the task-file flow". `docs/developer-guide/technical-architecture.md:61` lists the folder. `docs/testing/master-51f0c9a1/c-e2e-transcript.txt` is an old install transcript (history).

Reading depth: for each file I read the frontmatter and the first 40 to 120 lines, plus targeted greps. I did not read every line of the long templates.

### `src/superclaude/templates/documents/agent_template_worker.md`

| Field | Value |
|-------|-------|
| **What it does** | A fill-in skeleton for writing a new "Worker" agent file in the Rigorflow agent family (placeholder table plus a template body). |
| **Nature** | doc (template) |
| **References** | grep `agent_template_worker` over src, tests, scripts, plugins, skills, agents, .github: only `tests/unit/test_cli_install.py:301` (E2). Docs: `docs/developer-guide/agent-dispositions.md:59` names it as a leftover referrer of the removed `rf-assembler` agent. No command, skill or agent hit. |
| **CI/CD usage** | None by name. Copied by folder (E1) and checked by the install test (E2). E5. |
| **Superseded by / duplicates** | No superseding file found. Siblings `agent_template_analysis.md` and `agent_template_qa.md` cover other families. |
| **Risk notes** | Removal fails `test_cli_install.py` until line 301 is edited. No runtime effect: nothing reads it. |
| **Recommendation** | FLAG - STALE - its own line 4 says "COVERS: none (no agent in src/superclaude/agents/ follows this template today)". Action: the owner decides whether to retire it with its baseline entry at `test_cli_install.py:301`. Evidence that settles it: whether any new Worker-family agent is planned. |
| **Verification notes** | (1) Line 4 claim checked: only QA-family `rf-*` agents remain (E4), so it is true. (2) Line 5 source `04-worker-family-extraction.md`: Glob under `src/` finds 0. (3) Line 61 example `skills: - rf:task`: no such skill (E4). (4) Reference grep and install pin as above. |

### `src/superclaude/templates/documents/release-spec-template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in template for a release specification, with `{{SC_PLACEHOLDER:*}}` slots. This is the copy installed to `~/.claude/templates/documents/`. |
| **Nature** | doc (template) |
| **References** | grep `release-spec-template`: this path only at `tests/unit/test_cli_install.py:303`. Every command hit names the OTHER copy `src/superclaude/examples/release-spec-template.md`: `src/superclaude/commands/spec-panel.md:220,288,296`, `spec-panel-stoprule.md:229,294,302`, and the plugin copies. |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | Duplicate of `src/superclaude/examples/release-spec-template.md`, and the two have drifted. Line 26 here allows 4 `spec_type` values; line 27 of the examples copy allows 8 (adds migration, security, performance, docs). The examples copy also has an extra blank line at line 8. I compared the first 40 lines only. |
| **Risk notes** | The installed copy is the older one. The copy that `/sc:spec-panel` reads is under `src/superclaude/examples/`, which is not installed to `~/.claude/`. So in another project the command names a path that does not exist, while the installed copy is out of date. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - two drifted copies, and the command reads the one that is not installed. Action: make one copy canonical (the 8-value content) and point `spec-panel.md:220` at the installed path `~/.claude/templates/documents/release-spec-template.md`. Evidence that settles it: a full diff of the two files. |
| **Verification notes** | (1) Read lines 1-40 of both copies and compared them. (2) Grep for both paths in src, plugins, tests. (3) Confirmed `examples/` holds only `__init__.py`, `deep_research_workflows.md`, `release-spec-template.md`, `tdd_template.md` (Glob). (4) Install pin at `test_cli_install.py:303` and the examples pin at `:113`. |

### `src/superclaude/templates/documents/roadmap_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in template for a phased roadmap document with `{{RF_PLACEHOLDER:*}}` slots and guidance comments. |
| **Nature** | doc (template) |
| **References** | grep `roadmap_template` in src, tests, scripts, plugins: only `tests/unit/test_cli_install.py:303`. Docs: `docs/releases/v6.1.0.md:152` (listed as a known leftover) and `docs/reference/complexity-consumer-inventory.md:329,347`. No command, skill or agent hit. |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. Its own line 42 says to plan with `/sc:workflow` and `/sc:implement` instead. |
| **Risk notes** | Removal fails the install test until line 303 is edited. A user who fills the template gets broken status values (see below). |
| **Recommendation** | FLAG - STALE - it describes a removed flow and its frontmatter is corrupted. Lines 6-8 read `"ud83dudfe1 Draft"`, `"ud83duddfa Roadmap"`, `"ud83dudd3c High"`: emoji escapes that lost their backslashes. Lines 162, 194-195, 274, 298, 300 instruct the removed `/task-builder` and `/roadmap` skills. Action: rework it for `/sc:workflow`, or retire it with its baseline entry. |
| **Verification notes** | (1) Read lines 1-90 and confirmed the broken strings. (2) Line 42's claim that `/task`, `/task-builder`, `/roadmap` were removed: confirmed (E4). (3) Grep of the file for the removed skill names. (4) Reference grep and install pin. |

### `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md`

| Field | Value |
|-------|-------|
| **What it does** | A step-by-step checklist for creating a supplemental document in the "GFxAI documentation system", written as task checkboxes. |
| **Nature** | doc (checklist) |
| **References** | grep `supplemental-doc-creation-checklist` in src, tests, scripts, plugins: only `tests/unit/test_cli_install.py:304`. No command, skill, agent or sibling template names it. |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 304 is edited. Following it fails at the first step, because the files it tells the reader to open do not exist. |
| **Recommendation** | FLAG - BROKEN REFS - it describes another product's doc tree, and the listed false claims below show it cannot be followed here. Action: retire it with its baseline entry, or rewrite it against this repo. Evidence that settles it: whether anyone uses `supplemental_doc_template.md` through this checklist. |
| **Verification notes** | Claims checked and found false: (1) Lines 8, 21, 90, 91 require `Docs_product/DOCUMENTATION_CONTENT_SPEC.md` and `Docs_product/FILE_INVENTORY_STATUS.md`: Glob `{Docs_product,docs/docs-product}/**/{DOCUMENTATION_CONTENT_SPEC,FILE_INVENTORY_STATUS,user-activation}.md` finds 0. (2) Lines 35 and 38 say the template frontmatter is "TOML format with +++ delimiters ... lines 1-33": the template uses YAML `---`, lines 1-42. (3) Line 68 cites "What This Means for GFxAI" at line 79: it is at line 124. (4) Lines 96 and 103 use `user-activation.md` as the quality standard: not found by the same Glob. Claim found true: the template path `.claude/templates/documents/supplemental_doc_template.md` exists after sync. |

### `src/superclaude/templates/documents/supplemental_doc_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in template for a general reference document: YAML frontmatter, WHAT/WHY/HOW block, completeness checklist, contract table and content sections. |
| **Nature** | doc (template) |
| **References** | grep `supplemental_doc_template`: `src/superclaude/templates/documents/prd_template.md:1388`, `readme_template.md:510`, `operational_guide_template.md:662,669`, `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md:681`, the sibling checklist (many lines), and `tests/unit/test_cli_install.py:305`. No command, skill or agent hit. |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks the "See also" links in three sibling templates and fails the install test. |
| **Recommendation** | KEEP - VERIFIED OK - a usable generic template, installed by folder copy (E1) and linked from sibling templates (`prd_template.md:1388`). The Pass 1 doubt (no command names it) is true but applies to the whole `documents/` set. Minor leftover: three product-specific strings at lines 2 (`id: "GFXAI-[TOPIC-NAME]"`), 124 and 169. |
| **Verification notes** | (1) Read lines 1-80. (2) Grep for `GFxAI|GFXAI|^\+\+\+` in the file: 3 product strings, no TOML delimiters. (3) Sibling references confirmed by grep with line numbers. (4) Install pin at `test_cli_install.py:305`. |

### `src/superclaude/templates/documents/tdd_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in template for a Technical Design Document (about 1,310 lines), template version 1.2. |
| **Nature** | doc (template) |
| **References** | grep `tdd_template`: `prd_template.md:1385`, `technical_reference_template.md:697` (sibling links), `tests/unit/test_cli_install.py:305`, and `docs/reference/complexity-consumer-inventory.md:308,325,343`. No command, skill or agent names either copy (grep `examples/tdd_template|templates/documents/tdd_template` in `src/`: 0). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | Second copy at `src/superclaude/examples/tdd_template.md` (pinned at `test_cli_install.py:113`), drifted. That copy drops `autogen_method`, `parent_task`, `related_prd`, `related_tdd`, `ai_model`, `model_settings` and adds `feature_id`, `spec_type`, `complexity_score`, `quality_scores`, `approvers` and a "Sentinel self-check" block (its lines 15-26, 47-51, 60-73). It is about 45 lines longer. |
| **Risk notes** | This copy's "See also" links (`prd_template.md`, `technical_reference_template.md`, lines 1299-1300) resolve, because both siblings sit beside it. The same links in the examples copy (lines 1344-1345) are broken: `examples/` has neither file. Removing this copy breaks two sibling links and the install test. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - two drifted copies with no stated owner. Action: pick one. The examples copy carries the fields `/sc:spec-panel` reads; this copy is the one that gets installed and whose links work. Merge the pipeline fields into this file and drop the other, or the reverse with the links fixed. |
| **Verification notes** | (1) Read lines 1-75 and 1290-1311 of this file and lines 1-75 and 1335-1356 of the examples copy. (2) Glob of `src/superclaude/examples/*` to test the links. (3) Grep for both paths in `src/`. (4) Install pins at `test_cli_install.py:113` and `:305`. Not done: a full line-by-line diff of the two bodies. |

### `src/superclaude/templates/modularization-template-review/INDEX.md`

| Field | Value |
|-------|-------|
| **What it does** | Catalog of the 27 report-template files in this folder (26 `_template.md` plus 1 `.contract`), with report type, consumer and storage path per row. |
| **Nature** | doc (index) |
| **References** | `tests/unit/test_cli_install.py:306` (E2). Docs: E6. No command, skill, agent or cli file names it (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test. It is the only map of the folder, so removing it alone leaves 27 files with no description. |
| **Recommendation** | FLAG - STALE - it describes storage paths, consumers and neighbours that do not exist. Action: decide the fate of the whole folder (see the template profiles below). If it stays, rewrite the Storage column to the real path and correct the consumer column. |
| **Verification notes** | Claim true: 26 `_template.md` + 1 `.contract` (Glob of the folder: 26 + 1 + INDEX). Claims false: (1) Rows 11-15, 17-18, 20-37 give Storage under `.claude/templates/reports/`, a folder the file's own line 5 says was removed. (2) Line 5 says `ab-report_template.md` moved to `.claude/skills/skill-eval/templates/`: no `skill-eval` skill in `src/superclaude/skills/` (E4). (3) Lines 7 and 43 place four JSON schemas under `evals/engine/suites/`: Glob `evals/**` finds 0 files. (4) Consumer column names `task-builder` and `task` skills: absent (E4). |

### `src/superclaude/templates/modularization-template-review/analyst-completeness_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for an analyst's "research completeness" check (verdict, coverage audit, evidence quality, gaps; 9 sections). |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:11`, `tests/unit/test_cli_install.py:307`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 307 is edited. No runtime effect. |
| **Recommendation** | FLAG - STALE - its only consumer (line 47 `task-builder`, and line 58 "the /task-builder A.8 research quality gate") does not exist (E4). Action: one decision for the folder: wire these templates into a current skill, or retire the folder and its 28 baseline lines. |
| **Verification notes** | (1) Read lines 1-70. (2) Consumer check E4. (3) Line 31 `template_schema_doc` `.claude/templates/workflow/03_component_authoring_template.md`: the source file exists (Glob). (4) Line 19 `parent_doc: "templates/INDEX.md"`: absent at that path (E4). |

### `src/superclaude/templates/modularization-template-review/analyst-coverage-matrix_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template fixing the column layout of an analyst's coverage-audit table (required topic, covered or not, source files). |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:12`, `claim-evidence-matrix_template.md:17` (named as the file it was derived from), `tests/unit/test_cli_install.py:308`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. `claim-evidence-matrix_template.md` is a derivative, not a replacement. |
| **Risk notes** | Removal fails the install test and leaves a dangling `autogen_source` in the claim-evidence template. |
| **Recommendation** | FLAG - STALE - consumer `task-builder` (line 47) does not exist (E4). Same folder decision as above. |
| **Verification notes** | (1) Read lines 1-50. (2) E3 grep. (3) E4 consumer check. (4) Sibling reference at `claim-evidence-matrix_template.md:17` read directly. |

### `src/superclaude/templates/modularization-template-review/analyst-cross-validation_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for a claim-by-claim table that checks research claims against source code (1 section). |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:13`, `tests/unit/test_cli_install.py:309`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 309 is edited. No runtime effect. |
| **Recommendation** | FLAG - STALE - consumer `task-builder` (line 47) does not exist (E4). Same folder decision. |
| **Verification notes** | (1) Read lines 1-50. (2) E3 grep. (3) E4 consumer check. (4) `parent_doc` path absent (E4). |

### `src/superclaude/templates/modularization-template-review/analyst-gap-analysis_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template fixing the gap table layout (gap, current state, target state, severity) for an analyst's gap analysis. |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:14`, `tests/unit/test_cli_install.py:310`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 310 is edited. No runtime effect. |
| **Recommendation** | FLAG - STALE - consumer `task-builder` (line 48) does not exist (E4), and its line 22 citation is wrong. Same folder decision. |
| **Verification notes** | (1) Read lines 1-50. (2) Line 22 says `.claude/agents/rf-qa.md:189` is "the gap table column schema rf-qa validates against". `src/superclaude/agents/rf-qa.md:189` reads "**When:** After Phase 5 (Synthesis), before Phase 6 (Assembly)": not a table schema. (3) E3 grep. (4) E4 consumer check. |

### `src/superclaude/templates/modularization-template-review/analyst-synthesis-review_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for checking synthesis files against the research files they summarise, per file and in total (4 sections). |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:15`, `tests/unit/test_cli_install.py:311`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 311 is edited. No runtime effect. |
| **Recommendation** | FLAG - STALE - consumer `task-builder` (line 47) does not exist (E4). Same folder decision. |
| **Verification notes** | (1) Read lines 1-50. (2) E3 grep. (3) E4 consumer check. (4) `parent_doc` path absent (E4). |

### `src/superclaude/templates/modularization-template-review/claim-evidence-matrix_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for a "claim to evidence" matrix: two ten-column tables with a rule that any undischarged row forces a quarantine result (5 sections). |
| **Nature** | doc (template), status "draft", dated 2026-08-09 |
| **References** | `INDEX.md:16`, `qa-acceptance-methodology-audit_template.md:25`, `tests/unit/test_cli_install.py:312`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test and leaves a dangling `related_docs` entry in the audit template. |
| **Recommendation** | FLAG - BROKEN REFS - both consumers and both related schema files are missing. Action: confirm whether the "persona-agent" work lives in another repository; if so this template belongs there, not in an installed framework folder. |
| **Verification notes** | (1) Read lines 1-60. (2) Lines 49-50 consumers "run4-harness/harness.py matrix generator" and "acceptance-methodology auditor": grep `run4-harness|acceptance-methodology|persona-agent|claim-evidence-matrix` over src, tests, scripts, plugins, evals hits only this folder and `test_cli_install.py`. (3) Lines 25-26 `.claude/skills/persona-agent/templates/*.schema.md`: no `persona-agent` skill in src (E4). (4) Line 23 spec under `.dev/research/persona-agent-deep-runs/`: Glob found 0 files there; Glob may skip hidden folders, so this one is unconfirmed. |

### `src/superclaude/templates/modularization-template-review/codebase-research_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for a researcher's codebase findings, where every claim carries a verification tag and a file:line citation (3 sections). |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:17`, `tests/unit/test_cli_install.py:313`, and sibling templates (Pass 1 says two; I did not list them). No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 313 is edited. No runtime effect. |
| **Recommendation** | FLAG - STALE - it is the template for "/task-builder A.7 researcher output" (line 5), and its spec path at lines 22 and 24, `.claude/skills/task-builder/SKILL.md:545-554`, points at a skill that does not exist (E4). Same folder decision. |
| **Verification notes** | (1) Read lines 1-50. (2) E4 Glob for `task-builder`. (3) E3 grep. (4) Install pin at line 313. |

### `src/superclaude/templates/modularization-template-review/pipeline-complete_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Template for the "pipeline complete" summary block that a removed `team-lead` agent used to print at the end of a run (4 sections). |
| **Nature** | doc (template), status "draft", priority Low |
| **References** | `INDEX.md:18` (consumer "none"), `tests/unit/test_cli_install.py:314`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 314 is edited. No runtime effect: the file itself says its consumer is removed. |
| **Recommendation** | FLAG - STALE - strongest retirement candidate of the batch. Line 5 says the team-lead agent was "removed in the issue 572 cleanup", line 47 lists the consumer as "team-lead agent (removed)", and line 22's spec path is "removed team-lead agent prompt". Not DELETE only because the install test pins it; action: remove it together with baseline line 314 and the `INDEX.md:18` row. |
| **Verification notes** | (1) Read lines 1-50. (2) Glob `src/superclaude/agents/team-lead.md`: absent. (3) E3 grep. (4) Install pin at line 314. |

### `src/superclaude/templates/modularization-template-review/qa-acceptance-methodology-audit_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for an independent audit that re-derives every row of the claim-to-evidence matrix (8 sections, built on the QA lens template). |
| **Nature** | doc (template), status "draft", dated 2026-08-09 |
| **References** | `INDEX.md:19`, `tests/unit/test_cli_install.py:315`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. Derived from `qa-lens_report_template.md` (line 17). |
| **Risk notes** | Removal fails the install test until line 315 is edited. No runtime effect. |
| **Recommendation** | FLAG - BROKEN REFS - consumer "acceptance-methodology auditor agent" (line 50) is not an agent in `src/superclaude/agents/`, and line 26 points at a `persona-agent` skill that is absent (E4). Same question as the claim-evidence template: does this belong to another repository? |
| **Verification notes** | (1) Read lines 1-55. (2) Grep `acceptance-methodology` over src, tests, scripts, plugins, evals: only this folder and the install test. (3) E4 for `persona-agent`. (4) Lines 17 and 25 point at sibling files that exist (Glob of the folder). |

### `src/superclaude/templates/modularization-template-review/qa-consolidated-findings_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for merged, de-duplicated QA findings from several reviewer reports. |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:20`, `tests/unit/test_cli_install.py:316`, and `tests/skills/fixtures/review_severity_cap_edits.yaml:145` (line 102 of the template must read "/ 3"). That fixture is read by `tests/skills/test_review_severity_rule.py:289-293`. No command, skill or agent hit (E3). |
| **CI/CD usage** | Two test files read it (above). E1, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails two tests: the install pin, and the review-rule test, which opens this file and pins the fixture at 51 rows. |
| **Recommendation** | FLAG - STALE - it is written for "/task Step 6" and "/task-builder A.10/A.10.5" (line 4), and lines 22-23 point at `.claude/skills/task/SKILL.md` and `.claude/skills/task-builder/SKILL.md`, which do not exist (E4). Tests keep its wording in step with the live review rule, but nothing uses it. Same folder decision; if retired, also drop fixture row 145 and lower the count at `test_review_severity_rule.py:291`. |
| **Verification notes** | (1) Frontmatter grep (description, spec_path, related docs). (2) Fixture rows read. (3) Test loader read at `test_review_severity_rule.py:280-293`. (4) E4 consumer check. |

### `src/superclaude/templates/modularization-template-review/qa-cross-source-contradictions_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for a check that reads all source documents and lists contradictions between them. |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:21`, `tests/unit/test_cli_install.py:317`, `tests/skills/fixtures/review_severity_cap_edits.yaml:153` (read by `test_review_severity_rule.py:289-293`). No command, skill or agent hit (E3). |
| **CI/CD usage** | Two test files read it. E1, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test and the review-rule test (51-row pin). |
| **Recommendation** | FLAG - STALE - built for "the /task Fidelity Gate" (line 5); line 22 cites `.claude/skills/task/SKILL.md:390`, a skill that does not exist (E4). Same folder decision, with fixture row 153. |
| **Verification notes** | (1) Frontmatter grep. (2) Fixture row read. (3) E4 consumer check. (4) E3 grep. |

### `src/superclaude/templates/modularization-template-review/qa-fix-summary_template.md`

| Field | Value |
|-------|-------|
| **What it does** | A sub-template, not a standalone report: the shape of the "Actions Taken" section inside a fix agent's QA report, with a per-finding outcome table. |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:22`, `tests/unit/test_cli_install.py:318`, `tests/skills/fixtures/review_severity_cap_edits.yaml:161,169,177` (three rows on lines 96 and 105). No command, skill or agent hit (E3). |
| **CI/CD usage** | Two test files read it. E1, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test and three fixture rows of the review-rule test. |
| **Recommendation** | FLAG - STALE - its instructions (lines 58-68) tell an `rf-qa` or `rf-qa-qualitative` fix agent to fill this shape, but neither agent file mentions any template (E4: grep `_template|templates/` in both: 0). So the agents it is written for never load it. Same folder decision. |
| **Verification notes** | (1) Read lines 50-107. (2) Confirmed lines 96 and 105 already carry the "/ 3" and "max-3-cycle" wording the fixture expects. (3) Agent grep. (4) Pass 1 said the frontmatter depends on the removed `.claude/templates/reports/` path; I confirmed one hit of that pattern in the file (count grep) but did not read the line. |

### `src/superclaude/templates/modularization-template-review/qa-inventory_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for the inventory written before reviewers start: files under review, governing requirements, review plan and acceptance criteria. |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:23`, `tests/unit/test_cli_install.py:319`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 319 is edited. No runtime effect. |
| **Recommendation** | FLAG - STALE - written for "the /task executor's phase-gate setup" (line 4); that skill does not exist (E4). Its spec path (line 20) is `SPEC-1-templated-reports-canonical-rule-20260701.md`, a bare file name with no folder. Same folder decision. |
| **Verification notes** | (1) Frontmatter grep. (2) E4 consumer check. (3) E3 grep. (4) Not done: locating the SPEC-1 file. |

### `src/superclaude/templates/modularization-template-review/qa-lens_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | The base QA report layout shared by all reviewers: verdict, items reviewed, issues, actions taken, recommendations, a mandatory computed-confidence block (9 sections). |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:24`, `tests/unit/test_cli_install.py:320`, and sibling templates that build on it (for example `qa-fix-summary_template.md:60` and `qa-acceptance-methodology-audit_template.md:17`). No command, skill or agent hit (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test and leaves the sibling QA templates pointing at a missing base. It should only be removed with them. |
| **Recommendation** | FLAG - STALE - line 51-54 lists four "confirmed" consumers: `task`, `task-builder`, `rf-qa`, `rf-qa-qualitative`. The first two do not exist and the two agents never name a template (E4). Action: this is the one template worth wiring first if the set is kept: have `rf-qa.md` and `rf-qa-qualitative.md` name it as their output format. Otherwise retire it with the set. |
| **Verification notes** | (1) Read lines 44-118. (2) Line 101 cites the Confidence Gate Protocol at `rf-qa.md:471-521`: the heading is at `src/superclaude/agents/rf-qa.md:486`, inside that range, so the citation holds. (3) Agent grep for template names: 0. (4) Pass 1's "12 sibling templates depend on it" was not counted. |

### `src/superclaude/templates/modularization-template-review/qa-qualitative-operational_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for a content reviewer's "will this task file work in practice" check, with a five-axis column and a self-audit section. |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:25`, one sibling template, `tests/unit/test_cli_install.py:321`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 321 is edited. No runtime effect. |
| **Recommendation** | FLAG - STALE - written for "the /task-builder A.10.5" step (line 5); that skill does not exist (E4). Same folder decision. |
| **Verification notes** | (1) Frontmatter grep. (2) Line 23 cites `rf-qa-qualitative.md:819-891 (Output Format)` and `914-967 (Confidence Gate Protocol)`: the headings are at `src/superclaude/agents/rf-qa-qualitative.md:833` and `:928`, inside those ranges. (3) E4 consumer check. (4) E3 grep. |

### `src/superclaude/templates/modularization-template-review/qa-qualitative-sufficiency_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for a content reviewer's check that a generated task file contains the required QA steps. |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:26`, `tests/unit/test_cli_install.py:322`. No live consumer (E3). |
| **CI/CD usage** | None by name. E1, E2, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test until line 322 is edited. No runtime effect. |
| **Recommendation** | FLAG - STALE - line 24 cites `.claude/skills/task-builder/SKILL.md:1475-1492`, a skill that does not exist (E4). Same folder decision. |
| **Verification notes** | (1) Frontmatter grep. (2) E4 Glob for `task-builder`. (3) The `rf-qa-qualitative.md` ranges on line 24 hold (headings at 833 and 928). (4) E3 grep. |

### `src/superclaude/templates/modularization-template-review/qa-research-depth_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for a reviewer's check that research findings are deep, not just lists of file names. |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:27`, `tests/unit/test_cli_install.py:323`, `tests/skills/fixtures/review_severity_cap_edits.yaml:185` (read by `test_review_severity_rule.py:289-293`). No command, skill or agent hit (E3). |
| **CI/CD usage** | Two test files read it. E1, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test and the review-rule test (51-row pin). |
| **Recommendation** | FLAG - STALE - written for "the /task-builder A.8 research quality gate" (line 5); that skill does not exist (E4). Same folder decision, with fixture row 185. |
| **Verification notes** | (1) Frontmatter grep. (2) Fixture row read. (3) E4 consumer check. (4) Line 23 ranges into `rf-qa-qualitative.md` hold (833 and 928). |

### `src/superclaude/templates/modularization-template-review/qa-research-evidence_report_template.md`

| Field | Value |
|-------|-------|
| **What it does** | Report template for a reviewer's check that every research claim cites a real file path and line. |
| **Nature** | doc (template), status "draft" |
| **References** | `INDEX.md:28`, `tests/unit/test_cli_install.py:324`, `tests/skills/fixtures/review_severity_cap_edits.yaml:193` (read by `test_review_severity_rule.py:289-293`). No command, skill or agent hit (E3). |
| **CI/CD usage** | Two test files read it. E1, E5. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal fails the install test and the review-rule test (51-row pin). |
| **Recommendation** | FLAG - STALE - written for "the /task-builder A.8 research quality gate" (line 5); that skill does not exist (E4). Its spec path (line 23) points into a `.dev/tasks/to-do/TASK-RF-templated-reports-20260701-171419/` task folder, which marks it as output of a past task. Same folder decision, with fixture row 193. |
| **Verification notes** | (1) Frontmatter grep. (2) Fixture row read. (3) E4 consumer check. (4) Not done: checking whether the `.dev/tasks/to-do/...` path on line 23 still exists. |

## Broken References Found

- [ ] `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md:8,21,90,91` -> `Docs_product/DOCUMENTATION_CONTENT_SPEC.md`, `Docs_product/FILE_INVENTORY_STATUS.md`: files the checklist tells the reader to open; folder not in this repo
- [ ] `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md:96,103` -> `user-activation.md`: the quality standard to compare against; not found
- [ ] `src/superclaude/templates/documents/roadmap_template.md:162,194,274,298,300` -> `/task-builder`, `/roadmap` skills: removed in 6.1.0 (the file's own line 42)
- [ ] `src/superclaude/templates/documents/agent_template_worker.md:5` -> `04-worker-family-extraction.md`: named source; not under `src/`
- [ ] `src/superclaude/templates/modularization-template-review/INDEX.md:11-15,17-18,20-37` -> `.claude/templates/reports/`: Storage column; folder removed (the file's own line 5)
- [ ] `src/superclaude/templates/modularization-template-review/INDEX.md:5` -> `.claude/skills/skill-eval/templates/ab-report_template.md`: no `skill-eval` skill in `src/superclaude/skills/`
- [ ] `src/superclaude/templates/modularization-template-review/INDEX.md:7,43` -> `evals/engine/suites/`: no `evals/` folder
- [ ] every Phase 2 template in the folder, `parent_doc` line (for example `analyst-completeness_report_template.md:19`) -> `templates/INDEX.md`: the index is at `templates/modularization-template-review/INDEX.md`
- [ ] `codebase-research_template.md:22,24`, `qa-consolidated-findings_template.md:22-23`, `qa-cross-source-contradictions_template.md:22`, `qa-qualitative-sufficiency_report_template.md:24` -> `.claude/skills/task/SKILL.md`, `.claude/skills/task-builder/SKILL.md`: skills not in `src/superclaude/skills/`
- [ ] `claim-evidence-matrix_template.md:25-26`, `qa-acceptance-methodology-audit_template.md:26` -> `.claude/skills/persona-agent/templates/*.schema.md`: no `persona-agent` skill
- [ ] `analyst-gap-analysis_template.md:22` -> `.claude/agents/rf-qa.md:189`: the line exists but is not the gap table schema it is cited for
- [ ] `src/superclaude/examples/tdd_template.md:1344-1345` (outside this batch, found while comparing copies) -> `prd_template.md`, `technical_reference_template.md`: neither file is in `examples/`

## Remaining / Not Audited

- (none)

Limits of this audit: long templates were read in part (frontmatter and opening sections), not line by line. The two duplicate pairs (release spec, TDD) were compared on their first 40 to 75 lines and their endings, not by full diff. `.dev/` paths cited inside templates were not checked for existence.

## Summary

- KEEP: 1 | MOVE: 0 | DELETE: 0 | FLAG: 24 | Broken references: 12
