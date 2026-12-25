# Group 07: Templates and examples (Pass 3)

**Status**: Complete
**Files in group**: 127   **Profiled**: 9   **Sampled / directory-assessed**: 118
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Deep for duplicates, Medium otherwise

Group contents: `src/superclaude/templates/**` (52 = 13 documents + 28 modularization-template-review + 11 workflow), `src/superclaude/examples/**` (4), `plugins/superclaude/examples/**` (2), and `src/superclaude/skills/*/templates/**` (69 files in 13 skills).

## Directory-level assessments

### What installs the templates

- `src/superclaude/cli/install_templates.py:61` walks the whole folder (`source.rglob("*")`) and copies every file to `~/.claude/templates/`. It skips only `__pycache__` and a folder named `agent-memory` (lines 64, 70).
- It is called from `src/superclaude/cli/main.py:240` (install) and `main.py:428` (update, forced).
- `Makefile:164-173` (`make sync-dev`) does the same copy into `.claude/templates/`.
- All three sub-folders are copied: `documents/`, `workflow/` and `modularization-template-review/`. The docstring at `install_templates.py:4-5` names only `workflow/` and `documents/`, so it understates what gets installed.
- Nothing installs `src/superclaude/examples/`. Grep `examples` in `src/superclaude/cli/*.py`, `Makefile`, `pyproject.toml`, `scripts/*` finds no installer. It only rides in the wheel through `pyproject.toml:81` (`"src" = "superclaude/_src"`).

### `src/superclaude/templates/documents/` (13 files)

- **Purpose**: long-form document skeletons (PRD, TDD, release spec, README and so on).
- **Health**: mixed. Pass 2 flagged 8 of 13. The other 5 were KEEP in Pass 1.
- **Read here**: `release-spec-template.md` lines 1-60, plus heading and frontmatter greps of `tdd_template.md` and `prd_template.md`. The other 10 were not opened.
- **Runtime readers**: none found by path. Grep `documents/prd_template|documents/tdd_template` in `src/superclaude/{commands,skills,agents,core,rules,cli,hooks,scripts,output-styles,modes}` returned 0.
- **Cross-directory duplication**: two files have drifted twins in `src/superclaude/examples/` (see the matrix).

### `src/superclaude/templates/workflow/` (11 files)

- **Purpose**: task-file and planning templates.
- **Health**: poor as a set.
  - Four files are variants of one task template: `01_...generic_task.md`, `01_...generic_task__gfdoc.md`, `02_...complex_task.md`, `99_...generic_task_old.md`.
  - Four files (`03_project_plan`, `04`, `05`, `06`) serve a `/rf:project` pipeline that has no command here (already tracked in Pass 2).
  - `00_mdtm_template_simple_task.md` is a byte copy of a skill file.
- **Read here**: `00` in full (through its identical twin), `01` lines 1-130, `02` lines 1-135, `01__gfdoc` lines 1-110, `99_old` lines 1-60, `05_prd` lines 1-70, plus heading greps of 01, 02, gfdoc, 99 and 05. Not opened: `03_component_authoring`, `03_project_plan`, `04`, `06`, `changelog_template`.

### `src/superclaude/templates/modularization-template-review/` (28 files)

- **Purpose**: by its own `INDEX.md:3`, report templates "set aside here for review".
- **Health**: stale. Pass 2 flagged all 28, because the consumers `task-builder` and `task` do not exist. Confirmed here: Glob `src/superclaude/skills/task-builder/*`, `src/superclaude/skills/task/*`, `src/superclaude/templates/reports/*`, `src/superclaude/skills/skill-eval/**`, `evals/engine/suites/*` all return no files.
- **Read here**: `INDEX.md` in full, and lines 1-70 of `qa-research-depth_report_template.md` and `qa-research-evidence_report_template.md`. The other 25 were not opened.
- **New cross-cutting fact**: a folder that describes itself as set aside for review is installed for every user by the folder walk above. One exclusion at `install_templates.py:29` (`_PROTECTED_TARGET_SUBDIRS`) or removing the folder would stop that.
- **References**: grep `modularization-template-review` in `src`, `tests`, `scripts`, `plugins` finds only self-references, `tests/unit/test_cli_install.py:306-333` (the install list) and `tests/skills/fixtures/review_severity_cap_edits.yaml:145-225`. No command, skill or agent names the folder.
- **Internal duplication**: the two siblings I read share about 58 of their first 70 lines (the 51-line frontmatter block and the fill-instruction banner). Whole-file overlap was not measured.

### `src/superclaude/examples/` (4 files) and `plugins/superclaude/examples/` (2 files)

- **Purpose**: unclear. Two of the three markdown files are templates, not examples.
- **Health**: poor. All five non-empty files were flagged in Pass 2.
- **Folder-level verdict**: once the two template twins are merged into `templates/documents/`, the src folder holds only `deep_research_workflows.md` (flagged stale in Pass 2) and an empty `__init__.py`. That makes the whole folder a retirement candidate, together with the entry at `tests/unit/test_cli_install.py:111-115`.

### Skill-local `templates/` folders (69 files in 13 skills)

- **Purpose**: small stubs a skill or its script fills in (result blocks, comments, issue bodies, prompts).
- **Health**: good.
- **Files per skill**: sc-cleanup-audit-protocol 4, sc-cli-eval-protocol 2, sc-closeout-protocol 5, sc-coordinator-protocol 3, sc-decide-protocol 1, sc-issue-protocol 18, sc-iteration-clickup-protocol 6, sc-iteration-plan-protocol 18, sc-post-release-protocol 2, sc-release-pipeline-protocol 1, sc-release-protocol 1, sc-release-testing-protocol 7, sc-swarm-wizard-protocol 1.
- **Read in full (11)**: the six `result.md` files (closeout, release, release-pipeline, release-testing, iteration-clickup, iteration-plan `build/`), both `record.md` files (iteration-plan, release-testing), and `finding-profile.md` and `batch-report.md` of sc-cleanup-audit-protocol.
- **Named by their own skill**: grep `templates/[A-Za-z0-9_./{}<>*-]+` over the 13 skill folders shows each template of 10 skills named by its own `SKILL.md`, a ref or a script.
- **Exceptions**:
  - sc-iteration-plan-protocol loads 16 of its 18 by bare file name from scripts (Pass 1 cites the loader line for each; I did not re-verify those lines).
  - sc-cleanup-audit-protocol: nothing inside the skill names its four templates. Two are named by `src/superclaude/agents/audit-consolidator.md:128-129`, `batch-report.md` by `audit-analyzer.md:143` (Pass 1 citation), and `finding-profile.md` by nothing (profile below).
- **Cross-skill duplication**: none. The same-named `result.md` and `record.md` files are different schemas per skill.

## Profiles

Files already deep-profiled in Pass 2 (48), each "auto-KEEP: profiled in Pass 2 (<its recommendation>)":

- `src/superclaude/examples/deep_research_workflows.md` (FLAG, stale), `release-spec-template.md` (FLAG, broken refs), `tdd_template.md` (FLAG, stale). New relations in the matrix.
- `plugins/superclaude/examples/__init__.py` (KEEP), `deep_research_workflows.md` (FLAG, stale).
- `templates/documents/`: `GFxAI_Master_Documentation_Template.md`, `agent_template_analysis.md`, `agent_template_worker.md`, `release-spec-template.md`, `roadmap_template.md`, `supplemental-doc-creation-checklist.md`, `tdd_template.md` (all FLAG), `supplemental_doc_template.md` (KEEP).
- `templates/modularization-template-review/`: all 28 (FLAG). New relation: installed for every user (see above).
- `templates/workflow/`: `01_mdtm_template_generic_task__gfdoc.md` (KEEP), `03_component_authoring_template.md`, `03_project_plan_template.md`, `04_feature_brief_template.md`, `05_prd_template.md`, `06_architecture_proposal_template.md`, `99_mdtm_template_generic_task_old.md` (all FLAG). New relations in the matrix.

### `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`

| Field | Value |
|-------|-------|
| **What it does** | The 59-line plan skeleton that `/sc:workflow` fills in. |
| **Nature** | Template (markdown). |
| **References** | `tests/commands/test_workflow_command.py:17-24, 84, 89`; `tests/skills/test_workflow_remediation.py:4197-4201`; `tests/unit/test_cli_install.py:334`. No command, skill, agent, core or rules file names this path (grep `mdtm_template` in those folders: the only `00_` hits are `sc-workflow-protocol/SKILL.md:73` and `refs/quality-gates.md:18`, both pointing at the skill's own `refs/` copy). |
| **Similar files** | `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` and the plugin copy of that ref: 100% identical (same sha256, group `49a30ced5d71` in `exact-duplicates.md`). |
| **Superseded?** | Yes in practice. The skill reads its bundled `refs/` copy, and `test_workflow_command.py:83` forbids the skill from naming the `templates/workflow/` path. |
| **Currently used?** | Only as the comparison target of byte-identity tests and as an installed file nobody is told to open. |
| **Recommendation** | CONSOLIDATE into the skill's `refs/` copy (canonical, because it is the one the skill reads). Nothing unique to merge. Removing it means editing the three test locations above and the install list line. The identity test's docstring (`tests/skills/test_workflow_criteria_citation.py:6`) shows the duplication was deliberate, so this is an owner call. |

### `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md`

| Field | Value |
|-------|-------|
| **What it does** | 1342-line generic task-file template: frontmatter, a long "PART 1" instruction comment, then the "PART 2" skeleton. |
| **Nature** | Template (markdown). |
| **References** | `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:178`; `src/superclaude/rules/contextual/context_embedding.md:140` (which tells the reader to use `/rf:taskbuilder`); `tests/skills/test_review_severity_rule.py:185, 197`; `tests/skills/test_review_prompt_overrides.py:274`; `docs/reference/complexity-consumer-inventory.md:329, 347`; `tests/unit/test_cli_install.py:334`. |
| **Similar files** | `02_mdtm_template_complex_task.md`: about 90% (estimated by reading; lines 1-130 of 01 equal lines 1-133 of 02 apart from a 4-line banner, and 02 says at lines 77-78 it "Extends Template 01 with Section L"). `01_..._gfdoc.md`: about 60% (estimated by reading; same skeleton, 900 lines, older frontmatter). `99_..._old.md`: about 30% (estimated by reading; same frontmatter as gfdoc, different body layout). |
| **Superseded?** | No newer version. Its frontmatter comments at lines 23-24 name a "task-builder" that does not exist in this repo. |
| **Currently used?** | By two wording-pin tests and two rules files. No command or skill reads it. |
| **Recommendation** | FLAG (family finding, see the findings list). |

### `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md`

| Field | Value |
|-------|-------|
| **What it does** | 1519-line copy of template 01 plus a "Section L: Intra-Task Handoff Patterns". |
| **Nature** | Template (markdown). |
| **References** | `tests/skills/test_review_severity_rule.py:186, 198`; `tests/skills/test_review_prompt_overrides.py:275`; `POST-REFLECT-TASK.md:121`; `docs/reference/complexity-consumer-inventory.md:329, 347`; `tests/unit/test_cli_install.py:336`. No command, skill, agent, core or rules file names it. |
| **Similar files** | `01_mdtm_template_generic_task.md`: about 90% (estimated by reading). |
| **Superseded?** | No. It is the superset of 01. |
| **Currently used?** | Only by wording-pin tests and docs. |
| **Recommendation** | FLAG (same family finding). |

### `src/superclaude/templates/workflow/changelog_template.md`

| Field | Value |
|-------|-------|
| **What it does** | 351-line release-notes template. Not opened in this pass. |
| **Nature** | Template (markdown). |
| **References** | `src/superclaude/rules/core/changelog_maintenance.md:35, 106, 182` (by the installed path `~/.claude/templates/workflow/changelog_template.md`); `rules/core/DIRECTORY_STRUCTURE.md:179`; `tests/release_prep/test_check.py:723, 740`. |
| **Similar files** | None found by name (Glob and the two computed tables). |
| **Superseded?** | No evidence. |
| **Currently used?** | Yes, by the changelog rule above. |
| **Recommendation** | KEEP. |

### `src/superclaude/templates/documents/prd_template.md`

| Field | Value |
|-------|-------|
| **What it does** | 1397-line product-requirements template with numbered sections 1 to 19 and beyond (headings read by grep, body not opened). |
| **Nature** | Template (markdown). |
| **References** | `tests/unit/test_cli_install.py:302`; linked from sibling templates (Pass 1 citation). No command or skill names it by path. |
| **Similar files** | `templates/workflow/05_prd_template.md` (145 lines): under 5% (estimated by reading). 05 is a short planning sheet with 12 unnumbered sections for the missing `/rf:project` pipeline. The two share a topic, not text. |
| **Superseded?** | No. |
| **Currently used?** | Installed. No reader found. |
| **Recommendation** | KEEP. This settles the Pass 2 "possible duplicate" note on `05_prd_template.md`: it is not a copy. |

### `src/superclaude/templates/documents/{agent_template_qa,operational_guide_template,readme_template,technical_reference_template}.md`

Not opened in this pass. No same-named or same-hash file exists in either computed table. Pass 1 KEEP stands (references cited there: `tests/skills/test_review_severity_rule.py:184`, `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md:17`, `tests/unit/test_cli_install.py:301-306`). Recommendation: KEEP, with no cross-cutting relation found by name or hash only.

### `src/superclaude/examples/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty package marker. |
| **Nature** | Python package marker (0 bytes). |
| **References** | `tests/unit/test_cli_install.py:113`. |
| **Similar files** | Byte-identical to every other empty `__init__.py`, including `plugins/superclaude/examples/__init__.py` and `docs/Templates/__init__.py` (`same-name-pairs.md` lines 35, 77). Trivial. |
| **Superseded?** | No. |
| **Currently used?** | Nothing imports `superclaude.examples` (Pass 1 finding; not re-checked). |
| **Recommendation** | KEEP until the folder decision. It goes with the folder. |

### `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`

| Field | Value |
|-------|-------|
| **What it does** | States the mandatory per-file profile tables for Pass 2 (8 fields) and Pass 3 (7 fields), with validation rules. |
| **Nature** | Skill template (markdown). |
| **References** | Grep `finding-profile` in `src`, `tests`, `scripts`, `plugins`: one hit, `tests/unit/test_cli_install.py:201` (install list). Grep in `docs/**/*.md`, root `*.md`, `src/superclaude/{commands,agents,core}`: 0. No `SKILL.md`, rule or agent names it. |
| **Similar files** | Its Pass 3 table (lines 36-50) is written again in `src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md:39-49` and in `src/superclaude/agents/audit-comparator.md:40`. Those two are what agents actually read. `templates/batch-report.md` uses a different, bullet-style field list (lines 13-21) for the same findings. |
| **Superseded?** | In effect yes, by the rules file and the agent file. |
| **Currently used?** | Installed with the skill folder. No instruction tells any agent to open it. |
| **Recommendation** | FLAG. Either name it from `rules/pass2-*.md`, `rules/pass3-cross-cutting.md` and the audit agents as the single source of the profile tables, or remove it with the list entry at `test_cli_install.py:201`. |

### Other skill-local templates (68 files)

Reference check only. Pass 1 KEEP stands for all. No exact duplicate and no near copy across skills (see the matrix).

## Duplication Matrix

| File A | File B | Overlap % | Key Differences | Recommendation |
|--------|--------|-----------|-----------------|----------------|
| `src/superclaude/examples/release-spec-template.md` (268 lines) | `src/superclaude/templates/documents/release-spec-template.md` (264 lines) | 99% (6 differing lines, computed) | All 6 accounted for. One content difference: the `spec_type` placeholder lists 8 values in A (line 27: adds migration, security, performance, docs) and 4 in B (line 26). The other 4 are layout: one extra `>` line (A line 8) and 3 extra blank lines (92 vs 89 blank lines). | CONSOLIDATE. Canonical: B (the installed copy). Merge: A's line 27. Then repoint `commands/spec-panel.md:220` and `commands/spec-panel-stoprule.md:229`. Already tracked in Pass 2; this row settles the diff Pass 2 asked for. |
| `src/superclaude/examples/tdd_template.md` (1355) | `src/superclaude/templates/documents/tdd_template.md` (1310) | 97% (81 differing lines, computed) | A's frontmatter has 6 extra keys B lacks: `feature_id`, `spec_type`, `complexity_score`, `complexity_class`, `target_release`, `authors` (A lines 15-20), plus a `quality_scores` block (line 21). The drift runs both ways: section 17 is "Performance Budgets" in A (line 923) and "Performance Budget Enforcement" in B (line 889), and the line offset between matching headings changes at many sections (25 at "Document Information", 44 at "24. Release Criteria", back down at 17). Same version string "1.2" in both. | FLAG, already tracked in Pass 2. New fact: neither copy is a subset of the other, so a merge needs a real diff, not a copy. |
| `plugins/superclaude/examples/deep_research_workflows.md` (535) | `src/superclaude/examples/deep_research_workflows.md` (594) | 95% (59 differing lines, computed) | Not read here. Both were flagged stale in Pass 2, and the plugin drift is listed at `docs/testing/release/plugin-drift.md:46`. | Already tracked in Pass 2. Decide with the examples folder. |
| `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` | `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` (and its plugin copy) | 100% (same sha256, computed) | None. Identity is pinned by `tests/commands/test_workflow_command.py:84` and `tests/skills/test_workflow_remediation.py:4197-4201`. | CONSOLIDATE into the skill `refs/` copy (owner call, since the pin is deliberate). |
| `templates/workflow/01_mdtm_template_generic_task.md` (1342) | `templates/workflow/02_mdtm_template_complex_task.md` (1519) | about 90% (estimated by reading) | 02 adds a 4-line banner (lines 77-80), Section L, and a longer Execution Context. Identical frontmatter. | FLAG: keep one file with Section L marked optional, or state in one line why two are needed. |
| `templates/workflow/01_mdtm_template_generic_task.md` (1342) | `templates/workflow/01_mdtm_template_generic_task__gfdoc.md` (900) | about 60% (estimated by reading) | gfdoc has older frontmatter (no `version`, `spec_path`, `reflect_pre`, `reflect_post`, `related_prd`, `related_tdd`), says `.claude/workflows/` where 01 says `.gfdoc/workflows/` (line 70 vs 87), and has no "Execution Context" section. | FLAG: the core rule `src/superclaude/rules/core/ib_agent_core.md:464, 850` sends agents to gfdoc, while `rules/core/DIRECTORY_STRUCTURE.md:178` and `rules/contextual/context_embedding.md:140` name 01. Pick one. |
| `templates/workflow/99_mdtm_template_generic_task_old.md` (1099) | `templates/workflow/01_mdtm_template_generic_task__gfdoc.md` (900) | about 30% (estimated by reading) | Frontmatter lines 1-44 are identical. The body is laid out differently (no PART 1 / PART 2 split). | Already tracked in Pass 2 (99 is superseded). |
| `templates/workflow/05_prd_template.md` (145) | `templates/documents/prd_template.md` (1397) | under 5% (estimated by reading) | Different structure and audience. | Not duplicates. 05 stays with the Pass 2 `/rf:project` decision. |
| `modularization-template-review/qa-research-depth_report_template.md` | `modularization-template-review/qa-research-evidence_report_template.md` | about 80% of the first 70 lines (estimated by reading; whole file not measured) | Same 51-line frontmatter with 6 lines changed, same banner. | Already tracked in Pass 2 (folder decision). |
| `skills/sc-cleanup-audit-protocol/templates/finding-profile.md` lines 36-50 | `skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md:39-49` and `agents/audit-comparator.md:40` | the 7-field table: about 90% (estimated by reading) | Same seven fields, wording slightly shorter in the rules file. | FLAG (profile above). |
| Six skill `templates/result.md` files (closeout 36 lines, release 31, release-pipeline 23, release-testing 17, iteration-clickup 9, iteration-plan `build/` 12) | each other | under 10% pairwise (estimated by reading all six; the computed table only compares them with `plugins/.../sc-closeout-protocol/refs/result.md`, at 0-5%) | Each has a different top key and key set. They share only the idea of a result block. | KEEP all. |
| `skills/sc-iteration-plan-protocol/templates/record.md` (10) | `skills/sc-release-testing-protocol/templates/record.md` (19) | 7% (computed) | Unrelated records. | KEEP both. |
| `skills/sc-coordinator-protocol/templates/handoff.md` (21) | `commands/handoff.md` (39) | 34% (computed) | Not read here. One is a stub, the other a command. | Not assessed; left for Group 13 or 14. |
| `plugins/superclaude/skills/sc-closeout-protocol/templates/*` (5) | `src/...` same names | 100% (computed) | None. | Plugin mirror, Group 03's subject. |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- **CONSOLIDATE** `src/superclaude/examples/release-spec-template.md` into `src/superclaude/templates/documents/release-spec-template.md`. 99% overlap; the only content to carry over is the 8-value `spec_type` line. Already tracked in Pass 2; the open question there ("a full diff of the two files") is answered above.
- **CONSOLIDATE** `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` into `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`. 100% identical. The `templates/workflow/` copy has no reader except identity tests. New in Pass 3.
- **FLAG** the task-template family `templates/workflow/01_mdtm_template_generic_task.md`, `02_mdtm_template_complex_task.md`, `01_mdtm_template_generic_task__gfdoc.md`. These are three live variants of one template, and the rules disagree on which to use. Action: choose one canonical file and fix `ib_agent_core.md:464, 850`, `DIRECTORY_STRUCTURE.md:178`, `context_embedding.md:140`. Evidence that settles it: which file the current task-writing flow actually reads. I found no command or skill that reads any of them. New in Pass 3. (2 new FLAG files: 01 and 02. gfdoc was KEEP in Pass 2 and gets this relation added.)
- **FLAG** `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`. Nothing names it, and its content is repeated in the rules file and the comparator agent. New in Pass 3.
- **FLAG** `src/superclaude/templates/modularization-template-review/` (folder). Already tracked per file in Pass 2. New fact: `install_templates.py:61` and `Makefile:166` ship this review-only folder to every user, and the installer docstring (`install_templates.py:4-5`) says otherwise. Action: exclude or remove the folder, and correct the docstring. Not counted again in the summary.
- **FLAG** `src/superclaude/examples/` (folder). Already tracked per file in Pass 2. Folder-level action: retire it after the two merges. Not counted again.
- **DELETE**: none. Every candidate is pinned by an active test list (`tests/unit/test_cli_install.py:113, 199-202, 299-340`).
- **MOVE**: none.

## Broken References Found

All of these were verified by Glob in this pass. All sit in files Pass 2 already flagged, so they are evidence for those findings, not new issues.

- `src/superclaude/templates/modularization-template-review/INDEX.md:11-15, 17-18, 20-37` -> `.claude/templates/reports/<name>`: no `templates/reports/` folder exists under `src/superclaude/templates/`.
- `src/superclaude/templates/modularization-template-review/INDEX.md:5` -> `.claude/skills/skill-eval/templates/ab-report_template.md`: no `skill-eval` skill exists under `src/superclaude/skills/`.
- `src/superclaude/templates/modularization-template-review/INDEX.md:7, 43` -> `evals/engine/suites/`: the folder does not exist.
- `src/superclaude/templates/modularization-template-review/qa-research-depth_report_template.md:25` and `qa-research-evidence_report_template.md:25` -> `.claude/templates/reports/qa-lens_report_template.md`: missing; the file is in `modularization-template-review/`.
- `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:23-24` and `02_mdtm_template_complex_task.md:23-24` -> "task-builder": no such skill or command (Glob `src/superclaude/skills/task-builder/*`: none). This one is new, in two files not profiled in Pass 2.

Repo-rule note (rule 3: installed primitives must not point at `src/superclaude/...` paths): `src/superclaude/commands/spec-panel.md:220` and `src/superclaude/commands/spec-panel-stoprule.md:229` tell the agent to read `src/superclaude/examples/release-spec-template.md`. The same line is in `plugins/superclaude/commands/spec-panel.md:218`, `plugins/superclaude/commands/spec-panel-stoprule.md:229` and the fixture `tests/skills/fixtures/stoprule/spec-panel-armb-base.md:218`. Already tracked in Pass 2 (the `examples/release-spec-template.md` finding names both src lines). The plugin lines and the fixture need the same edit.

## Remaining / Not Audited

- Not opened: 10 of 13 `templates/documents/` files, 25 of 28 `modularization-template-review/` files, 5 of 11 `templates/workflow/` files, 58 of 69 skill-local templates, and both `deep_research_workflows.md` copies. For these I relied on the computed hash and same-name tables plus Pass 1/2 records.
- The three "estimated by reading" figures for the 01 / 02 / gfdoc / 99 family rest on the first 60-135 lines and the heading lists, not on a full diff. A real `diff` would give exact numbers.
- The 81 differing lines of the two `tdd_template.md` files were characterised from frontmatter and headings only.
- The loader lines Pass 1 cites for the 16 script-loaded sc-iteration-plan-protocol templates were not re-verified.
- Near-duplicate detection across differently named files was limited to what the two computed tables list and what I read. Renamed copies elsewhere would not show up.
- `.dev/` was not searched, per the audit rules.

## Summary
- DELETE: 0 | CONSOLIDATE: 2 | MOVE: 0 | FLAG: 3 | KEEP: 74 | Broken references: 5

Counting: CONSOLIDATE = the release-spec examples copy (already tracked) and the `templates/workflow/00` copy (new). FLAG = `01`, `02`, `finding-profile.md` (all new). KEEP = `changelog_template.md`, `prd_template.md`, 4 other documents templates, `examples/__init__.py`, 67 skill-local templates (68 minus `handoff.md`, which was not assessed). The 48 Pass 2 files keep their Pass 2 recommendation, less the one counted under CONSOLIDATE.

## Notes

- For Group 09: `install_templates.py` has no allow-list. Whatever lands under `src/superclaude/templates/` ships to users, which is how a 28-file review folder and a file named `..._old.md` got installed.
- For Group 09: `src/superclaude/rules/core/ib_agent_core.md:464, 850` names the template by the project-relative path `.claude/templates/workflow/...`, while `rules/core/changelog_maintenance.md:106` uses the installed `~/.claude/templates/workflow/...` form and explains the checkout fallback. I did not verify which one resolves for an installed user.
- For Group 13/14: the `spec_type` list is written in three places with two different value sets (8 values in both `examples/` files, 4 in the installed release-spec template).
- For Group 03: the plugin copies of the two spec-panel commands carry the same `src/superclaude/examples/...` path as the src copies.
