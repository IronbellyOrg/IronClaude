# Pass 1 Summary: Surface Scan

**Date Range**: 2026-12-25 to 2026-12-25
**Total Batches**: 69
**Total Files Audited**: 3448 / 3448 in scope
**Coverage**: 100%

---

## In plain words

Background: Pass 1 is the first, shallow look at every file of the repository at `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable`. Each file got one of three labels: DELETE (safe to remove, with proof that nothing uses it), REVIEW (a person or a later pass must decide) or KEEP (in use). Nothing was changed, moved or deleted.

What each answer does: No answer needed. This file only reports. The 3 DELETE findings and the 461 REVIEW files are proposals; the later passes (Pass 2, the structural look, and Pass 3, the cross-file comparison) refine them, and nothing is removed without a separate go from the owner.

Risks: Pass 1 read only the opening lines of most files, ran no test and did not search the `.dev/` folder. Many REVIEW files are pinned by tests that list file names, so removing them would break those tests. Treat every REVIEW line as a question, not a verdict.

---

## Aggregate Summary

| Category | Count | % of Total |
|----------|-------|-----------|
| DELETE | 3 | 0.1% |
| CONSOLIDATE | 0 | 0.0% |
| MOVE | 0 | 0.0% |
| FLAG (named REVIEW in Pass 1) | 461 | 13.4% |
| KEEP | 2984 | 86.5% |
| BROKEN REF | 0 | 0.0% |
| **Total** | **3448** | **100%** |

Notes on the table:

- Pass 1 uses only three labels: DELETE, REVIEW and KEEP. CONSOLIDATE, MOVE and BROKEN REF are labels of the later passes, so they are 0 here by design, not because none exist.
- Source of the counts: `.claude-audit/pass1/classification.tsv` (3448 lines, one per file). The 69 per-batch summary lines add up to the same numbers (DELETE 3, REVIEW 461, KEEP 2984).
- One `.gitignore` suggestion was made in the whole pass (batch 01): add `/return-contract.yaml`, but only if the tracked copy at the repository root is removed.
- Of the 461 REVIEW files, 44 carry the `[wiring]` tag. The tag means: a function accepts an optional piece of code that a caller may pass in, or a file holds a lookup table of functions, and nobody has yet checked that something really passes it in or reads it. No KEEP or DELETE line carries that tag.

### The 3 DELETE findings

All three were re-checked by the spot-check and confirmed.

1. `scripts/githubhttps.sh` (batch 01). Evidence line: "one-off personal setup: rewrites global git config and probes an unrelated third-party repo; transient, no successor needed (grep: 0 references, pattern: "githubhttps", searched src/ tests/ docs/ scripts/ plugins/ skills/ agents/ .github/ and root files; no glob loads scripts/*.sh)".
2. `docs/Templates/__init__.py` (batch 17). Evidence line: "0-byte file, only file in its folder; no `docs/__init__.py` parent. grep `docs/Templates|docs\.Templates|import plugins` in src/, tests/, scripts/, plugins/, docs/, root files, .github/: 0 matches. Not in wheel/sdist globs (pyproject.toml:73-92). Real templates: `src/superclaude/templates/`."
3. `src/superclaude/__version__.py` (batch 18). Evidence line: "stale `__version__ = "0.4.0"`; grep `__version__\.py|from \.__version__|from superclaude\.__version__|superclaude\.__version__ import` over all non-hidden paths: 0 matches. Successor: `src/superclaude/__init__.py:8` (6.5.0); `pyproject.toml:7` version is static, no dynamic loader."

### The 461 REVIEW files by theme

Every REVIEW file is in exactly one row, and the counts add up to 461. The grouping is the consolidator's, made from the evidence lines in `classification.tsv`; the batch reports do not name these themes.

| # | Theme | Count | Example paths | Batches |
|---|-------|-------|---------------|---------|
| 1 | Old release test records under `docs/testing/`, each tied to one past version (hand-test guides, run scripts, transcripts, reports). Newer records exist; most say they are kept "as history". | 68 | `docs/testing/master-51f0c9a1/user/D01-install-upgrade-doctor.md`, `docs/testing/v5.0.0/user/D10-sprint.md`, `docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md`, `docs/testing/v6.4.0/c-e2e-run.sh`, `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt` | 01, 06, 07, 08 |
| 2 | The `src/superclaude/cli/audit/` package: 40 modules that only their own tests and each other import. No shipped command uses them. One (`reachability.py`) has no importer and no test at all. Two of the 40 also carry the `[wiring]` tag. | 40 | `src/superclaude/cli/audit/classification.py`, `src/superclaude/cli/audit/wiring_gate.py`, `src/superclaude/cli/audit/reachability.py`, `src/superclaude/cli/audit/validation.py`, `src/superclaude/cli/audit/spot_check.py` | 19 |
| 3 | Files in use that are held back only by the `[wiring]` rule (optional pass-in function or lookup table whose callers were not traced): 27 in `src/` and `scripts/`, 12 in `tests/`. | 39 | `scripts/worktree_cleanup.py`, `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/engine/contract.py`, `src/superclaude/cli/swarm/reduce.py`, `tests/issue_watch/conftest.py` | 18, 19, 20, 21, 22, 23, 24, 25, 28, 29, 32, 33, 39, 43, 44 |
| 4 | Product code with no caller in shipped code, outside the audit package (only tests, a re-export line or nothing uses it). Eleven of the 20 are in `src/superclaude/cli/pipeline/`. | 20 | `src/superclaude/cli/pipeline/executor.py`, `src/superclaude/cli/pipeline/dataflow_pass.py`, `src/superclaude/cli/vocabulary.py`, `src/superclaude/execution/reflection.py`, `src/superclaude/cli/issue_pipeline/brief.py` | 21, 22, 23, 24, 26 |
| 5 | Old copies of agents, commands and one skill in the root folders `agents/`, `commands/` and `skills/`. The installer reads `src/superclaude/` only; most command copies have a corrupted `/sc:sc:sc:` heading; three agents were retired. Four are pinned by path in tests. | 42 | `agents/sc-pm-agent.md`, `agents/sc-business-panel-experts.md`, `commands/sc-spec-panel.md`, `commands/sc-workflow.md`, `skills/confidence-check/SKILL.md` | 05, 54, 60 |
| 6 | Plugin mirror (`plugins/superclaude/`): empty `__init__.py` marker files that nothing imports. | 12 | `plugins/superclaude/__init__.py`, `plugins/superclaude/agents/__init__.py`, `plugins/superclaude/mcp/configs/__init__.py`, `plugins/superclaude/skills/confidence-check/__init__.py` | 17, 18 |
| 7 | Plugin mirror: content copies with no loader (the plugin build skips `core/`, `mcp/`, `modes/`, `examples/`). Thirteen of them are on the list of copies that differ from their `src/` twin, `docs/testing/release/plugin-drift.md` (twelve per the batch evidence, plus the freshness hook per validator report 1). | 20 | `plugins/superclaude/core/RULES.md`, `plugins/superclaude/mcp/MCP_Tavily.md`, `plugins/superclaude/modes/MODE_Orchestration.md`, `plugins/superclaude/agents/deep-research.md`, `plugins/superclaude/hooks/scripts/freshness-file-changed.sh` | 01, 08, 18, 58, 59 |
| 8 | Empty or one-line `__init__.py` files inside hyphen-named skill folders in `src/` (a hyphenated folder cannot be imported as a Python package). | 8 | `src/superclaude/skills/confidence-check/__init__.py`, `src/superclaude/skills/sc-reflect-protocol/__init__.py`, `src/superclaude/skills/sc-task-protocol/__init__.py` | 27, 28 |
| 9 | Templates under `src/superclaude/templates/`: 28 "set aside for review" files in `modularization-template-review/`, templates of another product (GFxAI), templates for a pipeline (`/rf:project`) and agents that no longer exist, and duplicates. All are pinned by the install file list test. | 43 | `src/superclaude/templates/modularization-template-review/INDEX.md`, `src/superclaude/templates/documents/GFxAI_Master_Documentation_Template.md`, `src/superclaude/templates/workflow/05_prd_template.md`, `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md`, `src/superclaude/templates/documents/tdd_template.md` | 09, 68, 69 |
| 10 | Other content files in `src/superclaude/` that are packaged but that no installer, command or skill reads: mode files, tool-server notes and configs, examples, two business-panel files, two rule files, two stale folder READMEs. | 20 | `src/superclaude/modes/MODE_Introspection.md`, `src/superclaude/mcp/configs/airis-agent.json`, `src/superclaude/mcp/MCP_Mindbase.md`, `src/superclaude/examples/tdd_template.md`, `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md` | 05, 08, 62, 63 |
| 11 | Dormant or half-connected shipped pieces: a hook that is installed but never registered, a command and skill whose default target folder is gone, eval case lists that the runner cannot replay, a skill no command calls, an overdue review checklist. | 10 | `src/superclaude/hooks/scripts/freshness-file-changed.sh`, `src/superclaude/commands/validate-tests.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-bare-review/SKILL.md`, `src/superclaude/cli/eval/suites/workflow_after_merge_rule.yaml` | 02, 05, 08, 09, 61, 64 |
| 12 | Test fixtures and recorded data that no test opens (several wait on a "swap for load_fixture" step that never happened; some are records of a stopped study). | 30 | `tests/pr_submit/fixtures/review-clean.json`, `tests/sweep/fixtures/captured-tab-map-1.json`, `tests/review/grader_eval/results.jsonl`, `tests/swarm/fixtures/bare_review_v1/golden/all-success/return-contract.yaml`, `tests/audit/fixtures/broken_registry.py` | 04, 10, 12, 13, 14, 29 |
| 13 | Tests and test helpers whose target is gone, that test only themselves, that test one-time research code under `.dev/`, or that currently check nothing. | 27 | `tests/audit/test_execution_context_full.py`, `tests/audit-trail/audit_writer.py`, `tests/skills/test_issue_jev_forms.py`, `tests/swarm/test_bare_review_golden_regen.py`, `tests/cli/test_mcp_project_config.py` | 15, 28, 29, 30, 32, 33, 34, 46, 47, 48, 50, 51 |
| 14 | `docs/memory/`: 28 per-worktree notes written by `/sc:reflect` (`deviation-patterns-*.md`, many for worktrees that are probably gone) and 7 PM Agent files from 2025-10 that their own text or their README calls historical. | 35 | `docs/memory/reflect/deviation-patterns-issue-305-pr-submit-conflicts.md`, `docs/memory/reflect/deviation-patterns-issue-1741.md`, `docs/memory/last_session.md`, `docs/memory/pm_context.md`, `docs/memory/workflow_metrics.jsonl` | 05, 56, 57, 69 |
| 15 | `docs/generated/contributor-knowledge-base/`: a generated bundle that states version 4.2.0 and is linked only from inside itself. | 7 | `docs/generated/contributor-knowledge-base/README.md`, `docs/generated/contributor-knowledge-base/repository-overview.md`, `docs/generated/contributor-knowledge-base/cli-api-inventory.md`, `docs/generated/contributor-knowledge-base/visual-architecture-summary.md` | 56 |
| 16 | One-time design notes, review records and unlinked documents elsewhere in `docs/`. | 25 | `docs/designs/orchestrator-mode-review-1.md`, `docs/designs/peer-coordinator-checks.md`, `docs/designs/prd-spec-flag.md`, `docs/developer-guide/git-standards-protocols.md`, `docs/releases/v6.3.0.md` | 05, 54, 55, 56, 57 |
| 17 | One-off or uncalled scripts. | 7 | `scripts/cleanup.sh`, `scripts/build_superclaude_plugin.py`, `scripts/ab_test_workflows.py`, `repro/boundary_fork_repro.py`, `src/superclaude/scripts/clean_command_names.py` | 01, 18, 27 |
| 18 | Clutter at the repository root: stale generated indexes, a finished task file, wrong version numbers, files still written for the upstream project. All 8: `return-contract.yaml`, `PROJECT_INDEX.json`, `PROJECT_INDEX.md`, `package.json`, `POST-REFLECT-TASK.md`, `SECURITY.md`, `VERSION`, `superclaude`. | 8 | `PROJECT_INDEX.md`, `package.json`, `VERSION`, `SECURITY.md`, `return-contract.yaml` | 01, 04, 53, 69 |
| | **Total** | **461** | | |

---

## Coverage Metrics

- **Files in scope**: 3448 (the ordered file list printed by `repo-inventory.sh`)
- **Files audited**: 3448 (68 batches of 50 plus one batch of 48; every batch header reads "Files audited: N / N")
- **Coverage percentage**: 100%
- **Files not reached**: 0. Every inventory file appears exactly once in `.claude-audit/pass1/classification.tsv`. All 69 "Remaining / Not Audited" sections say none.
- **Default exclusions applied** (`repo-inventory.sh` floor, every project):
  hidden paths (`.claude/`, `.dev/`, `.github/` and anything else starting with `.`),
  BMAD directories (`_bmad/`, `_bmad-output/`, `_planning-input/`),
  audit output (`.claude-audit/`).
- **Find-fallback exclusions** (non-git enumeration only): no sign in the inputs that the fallback was used.
- **Project exclusions applied** (from `.claude-audit/SCOPE.md` `EXCLUDE: <regex>` lines, if any): (none). The project has no SCOPE.md.
- **Batching note**: the script's own batch numbering is broken (it printed 36 uneven batches of 47 to 270 files), so the orchestrator re-split the script's ordered file list into 69 batches of 50 (the last holds 48). The file list itself was not changed.
- **What "audited" means in Pass 1**: the scanner read the opening lines of each file (between 12 and 60 lines, depending on the batch) and searched for references to it. The batch reports say plainly what was not done: no test was run; `.dev/` was not searched (hits there count as history); plugin copies were not compared byte for byte with their `src/` twins; binary files (`.pty`, `.z`) were checked by reference only.

---

## Cross-Agent Patterns

Systemic findings detected across multiple batches:

### Pattern 1: The same content lives in up to three trees

- **Observed in**: Batches 01, 05, 08, 17, 18, 54, 58, 59, 60
- **Description**: `src/superclaude/` is the source. `plugins/superclaude/` is a mirror of it. The root folders `agents/`, `commands/` and `skills/` hold a third, older set. The installer reads only `src/superclaude/` (`src/superclaude/cli/install_agents.py:125`, `src/superclaude/cli/install_commands.py:146`); the root `skills/` folder is only a fallback (`src/superclaude/cli/install_skill.py:95`).
- **Impact**: 74 REVIEW files (themes 5, 6 and 7). The plugin build is itself marked broken (`Makefile:607`, because `plugins/superclaude/manifest/` is missing; batches 18, 58, 59, 69), so whether the mirror ships anywhere is unverified.
- **Recommendation**: decide the mirror policy once (keep, regenerate or drop each tree), then apply it to all three themes together. Pass 3 should compare the copies byte for byte first.

### Pattern 2: Version-pinned release test records pile up

- **Observed in**: Batches 01, 06, 07, 08
- **Description**: each release leaves a full folder under `docs/testing/` (`v5.0.0`, `v6.0.0`, `master-51f0c9a1`, `v6.4.0`, `v6.4.1`). Later folders supersede or "carry forward" earlier guides, and the hand-test guide format was dropped (`docs/testing/v6.4.0/README.md:5`).
- **Impact**: 68 REVIEW files (theme 1). The folders cite each other through manifests and "Supersedes" lines, so they cannot be judged file by file.
- **Recommendation**: one owner decision on a retention rule for old release records (for example keep the newest N, or keep reports and drop guides), then apply per folder.

### Pattern 3: Code that only tests use

- **Observed in**: Batches 19, 21, 22, 23, 24, 26
- **Description**: whole modules have tests but no caller in shipped code: the 40-module `src/superclaude/cli/audit/` package, a chain in `src/superclaude/cli/pipeline/`, and single modules such as `src/superclaude/cli/prompt_policy.py`.
- **Impact**: 60 REVIEW files (themes 2 and 4). The pipeline modules cannot be removed alone: `src/superclaude/cli/pipeline/__init__.py` imports each of them (batch 22). The same holds for `src/superclaude/execution/reflection.py` through `src/superclaude/execution/__init__.py:23` (validator report 3).
- **Recommendation**: Pass 2 should apply one rule to "tests only" modules. The validators found the scanners applied two (validator reports 2 and 3: `audit/credential_scanner.py` and `pr_submit/recovery.py` were kept on test references, while similar modules went to REVIEW).

### Pattern 4: Wiring flags record only where the hook is declared

- **Observed in**: Batches 18, 19, 20, 21, 22, 23, 24, 25, 28, 29, 32, 33, 39, 43, 44
- **Description**: 44 files carry `[wiring]`. Each finding names the line where the optional pass-in function or lookup table is declared and says the path "needs verification"; none traces who passes it in.
- **Impact**: 44 REVIEW files, most of them otherwise in use. The validators already traced several: the test helpers they sampled are live (validator reports 4 and 5), the hooks of `src/superclaude/cli/pipeline/process.py` and `src/superclaude/cli/swarm/dispatch.py` are connected, and `home_factory` (eval runner) and `target_loader` (swarm preflight) are passed in by tests only (validator report 3).
- **Recommendation**: Pass 2 fills the chain for each and moves the live ones to KEEP. The check was a single-line pattern search (batches 18, 21, 39), so a signature split over several lines may have been missed in files now marked KEEP.

### Pattern 5: Files kept alive only by a file list or a folder scan in a test

- **Observed in**: Batches 05, 08, 27, 28, 54, 59, 63, 68, 69
- **Description**: many otherwise unused files are named in the install file lists of `tests/unit/test_cli_install.py`, or swept up by the folder scan in `tests/skills/test_issue_worker_agents.py` (lines 795, 797, 798, 799), or listed in `docs/testing/release/plugin-drift.md` (which `tests/skills/test_release_testing_baselines.py:34` checks).
- **Impact**: removing such a file breaks a test even though nothing uses the file. This applies to every template in theme 9 (batch 68 note), to the content files of theme 10 and to the plugin copies in theme 7.
- **Recommendation**: every removal proposal in later passes must name the test edit that goes with it.

### Pattern 6: Empty package marker files where no import is possible

- **Observed in**: Batches 17, 18, 27, 28, 29
- **Description**: empty or one-line `__init__.py` files sit in `plugins/superclaude/` (not a Python package) and in hyphen-named skill folders (not importable). One of them was already clear enough to be a DELETE (`docs/Templates/__init__.py`).
- **Impact**: 20 REVIEW files (themes 6 and 8) plus `tests/audit-trail/__init__.py`. The `src/` ones are listed in the wheel-content test (`tests/unit/test_cli_install.py:176`, `:247`, `:267`).
- **Recommendation**: one decision for the whole group.

### Pattern 7: Leftovers of removed features and of other projects

- **Observed in**: Batches 05, 07, 30, 53, 55, 63, 68, 69
- **Description**: files still describe things that are gone: the task-builder skill (removed in 6.1.0), the `/rf:project` pipeline, the team-lead agent, the `sprint`, `roadmap` and `prd` commands, the `/sc:index-repo` generator. Others belong to different products or to the upstream project: GFxAI templates, a "Rigorflow Framework" directory map, a git standards document "imported from another project", `SECURITY.md` with the upstream maintainer's contact.
- **Impact**: spread over themes 1, 9, 10, 13, 16 and 18.
- **Recommendation**: Pass 2 confirms for each that the described feature is really gone; these are the strongest candidates to become DELETE.

### Pattern 8: Stale version numbers in several places

- **Observed in**: Batches 04, 18, 28, 53, 56, 69
- **Description**: `pyproject.toml:7` says 6.5.0. Other files say otherwise: `VERSION` 3.7, `package.json` 4.1.7, `src/superclaude/__version__.py` 0.4.0 (DELETE), `tests/__init__.py` 0.4.0, `PROJECT_INDEX.md` and `PROJECT_INDEX.json` 4.3.5, `docs/generated/contributor-knowledge-base/repository-overview.md` 4.2.0.
- **Impact**: 6 REVIEW files and 1 DELETE.
- **Recommendation**: treat as one finding in Pass 3 (one source for the version).

### Pattern 9: Fixtures recorded for a test that never read them

- **Observed in**: Batches 04, 12, 13, 14, 29
- **Description**: recorded data files sit beside tests that still use inline data ("Phase 10: swap for load_fixture" comments in `tests/pr_submit/test_detection_contract.py`), or are named only in a `SOURCES.md` or README as reference evidence.
- **Impact**: 30 REVIEW files (theme 12).
- **Recommendation**: per fixture folder, either connect the fixture to its test or drop it; an owner call on whether "reference evidence" is a reason to keep.

### Pattern 10: Tests in scope depend on the excluded `.dev/` folder

- **Observed in**: Batches 10, 32, 47, 49
- **Description**: `.dev/` is outside the audit scope, yet tests read it: research code under `.dev/issues/1731/research/` and `.dev/issues/1104/research/` (batch 47), scripts under `.dev/issues/923/rescore/` (batch 10), a `.dev/designs/` spec (batch 32). Several swarm test docstrings cite `.dev/releases/Current/MultiModelSwarm/...` files that a search did not find (batch 49).
- **Impact**: cleaning or archiving `.dev/` can break tests; 7 REVIEW files directly (the six research tests of batch 47 and `tests/cli/eval/test_panel_slots.py`).
- **Recommendation**: Pass 2 lists every test that reads `.dev/`.

### Pattern 11: The same limits of method in nearly every batch

- **Observed in**: nearly all batches (stated in their method notes)
- **Description**: only the opening lines were read; no test was run, so "referenced" means a loader line exists, not that the test passes; `.dev/` was not searched; byte equality of copies was not checked; some batches did not search root files such as `Makefile` and `pyproject.toml` (batches 12, 15, 68), and batches 20, 66 and 67 searched a narrow set of folders because every file already had an active reference.
- **Impact**: KEEP is "has a live reference", not "is correct or current". REVIEW evidence that says "only" can be an undercount: the spot-check found exactly that kind of slip (see Validation Results).
- **Recommendation**: later passes re-run reference searches across the whole tree before any removal.

---

## Validation Results (Spot-Check)

- **Files spot-checked**: 345 (10.0% of the 3448 audited; 5 per 50-file batch over 69 batches): 3 DELETE (all of them), 90 REVIEW, 252 KEEP. Seven validators, one report each: `.claude-audit/validation/pass1-validation-1.md` to `pass1-validation-7.md`; tally in `.claude-audit/validation/pass1-validation-result.md`.
- **Confirmed**: 341 (48, 50, 50, 49, 50, 50 and 44 across the seven groups).
- **Discrepancies found**: 4 (1.2%). Critical ones (a DELETE on a file that is referenced): 0. No discrepancy changes a classification.
- **Discrepancy details**:
  - `plugins/superclaude/hooks/scripts/freshness-file-changed.sh` (group 1): the scanner claimed "no test pins this copy"; verification found `docs/testing/release/plugin-drift.md:48` lists it and `tests/skills/test_release_testing_baselines.py:34` checks that list. REVIEW stands.
  - `docs/testing/v5.0.0/user/D15-eval-harness.md` (group 1): the scanner claimed it is cited only by one manifest; verification found four more files cite it. REVIEW stands.
  - `tests/cli/eval/test_exit_codes.py` (group 4): the scanner's note said all skip guards are stale; verification found only the first is (the guards at lines 224 and 391 still fire). KEEP stands.
  - `src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md` (group 7): the scanner called it a second copy of the lens template; verification found its content differs. REVIEW stands.
- **Validation status**: PASS (threshold: under 20% discrepancies and no critical one). The tally file marks the first, second and fourth items "corrected in Pass 2"; the third is a correction to a note only.

---

## Deduplication Notes

No file was classified twice: `classification.tsv` holds each of the 3448 files exactly once. The items below are single subjects whose files landed in different batches and should be decided together.

- **Unregistered freshness hook**: plugin copy in Batch 01, source copy `src/superclaude/hooks/scripts/freshness-file-changed.sh` in Batch 02. One subject, counted in themes 7 and 11.
- **Root legacy command copies**: `commands/sc-spec-panel.md` and `commands/sc-test.md` in Batch 05, the other 18 in Batch 54. One subject (theme 5).
- **`release-spec-template.md` twins**: `src/superclaude/examples/` copy in Batch 08, `src/superclaude/templates/documents/` copy in Batch 09. They already differ at line 8.
- **`tdd_template.md` twins**: `src/superclaude/examples/` copy in Batch 63, `src/superclaude/templates/documents/` copy in Batch 68.
- **validate-tests command and its skill**: command in Batch 08, skill file in Batch 09, the skill folder's `__init__.py` in Batch 28. Same missing target folder `tests/sc-task/`.
- **`clean_command_names.py`**: plugin copy in Batch 18, source copy in Batch 27.
- **Stale project index**: `PROJECT_INDEX.json` in Batch 04, `PROJECT_INDEX.md` in Batch 53. Validator report 6 adds a live reader the scanner missed: `src/superclaude/execution/reflection.py:321`, plus `README.md:225` and `src/superclaude/agents/repo-index.md:17`.
- **Bare-review golden files**: three `return-contract.yaml` fixtures in Batch 04, the regenerator test `tests/swarm/test_bare_review_golden_regen.py` in Batch 48 (its input script is gone).
- **Workflow metrics set**: scripts `scripts/ab_test_workflows.py` and `scripts/analyze_workflow_metrics.py` in Batch 18, schema document in Batch 56, data files `docs/memory/workflow_metrics.jsonl` and `docs/memory/patterns_learned.jsonl` in Batch 69.
- **Broken plugin build**: `scripts/build_superclaude_plugin.py` in Batch 18 and `VERSION` (which only that script reads) in Batch 69; the same `Makefile:607` note is cited in Batches 18, 58, 59 and 69.
- **Mode, tool-server and business files, source against plugin copy**: source copies in Batches 08, 62, 63; plugin copies in Batches 08 and 59 (for example `MODE_Task_Management.md`, `MCP_Morphllm.md`, `BUSINESS_SYMBOLS.md`).
- **confidence-check skill in three trees**: plugin marker in Batch 18, source marker in Batch 27, root `skills/confidence-check/SKILL.md` in Batch 60.
- **Audit package and its fixtures**: package modules in Batch 19, fixtures under `tests/audit/fixtures/` in Batch 29.
- **Orchestrator-mode review records**: all three in Batch 55; validator report 6 notes they cite each other and should be decided together.

---

## Quality Gate Status

| Gate | Status | Evidence |
|------|--------|---------|
| All batches complete | PASS | 69/69 batches completed; every batch header reads "Status: Complete" |
| Required sections present | PASS | all six sections (Safe to Delete, Need Decision, Keep, Add to .gitignore, Remaining / Not Audited, Summary) found in each of the 69 reports (414 headings = 69 x 6) |
| Mandatory profiles complete | Not applicable | Pass 1 writes one evidence line per file, not file profiles; profiles are a Pass 2 deliverable. No profile completion rate exists to report. |
| Spot-check validation | PASS | 4 discrepancies in 345 (1.2%), 0 critical; all 7 validator reports say PASS |
| Coverage threshold met | PASS | 100% (3448 of 3448). The inputs give no numeric target; 100% is the maximum. |

**Overall Pass Status**: PASS

---

## Batch Reports Index

Agent for every batch: audit-scanner, run on the model Fable 5.2 (Agent tool model override). The Counts column is DELETE / REVIEW / KEEP from each report's Summary line.

| Batch | Agent | Files | Counts | Status | Report Path |
|-------|-------|-------|--------|--------|-------------|
| 1 | audit-scanner | 50 | 1 / 8 / 41 | Complete | `.claude-audit/pass1/batch-01.md` |
| 2 | audit-scanner | 50 | 0 / 4 / 46 | Complete | `.claude-audit/pass1/batch-02.md` |
| 3 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-03.md` |
| 4 | audit-scanner | 50 | 0 / 5 / 45 | Complete | `.claude-audit/pass1/batch-04.md` |
| 5 | audit-scanner | 50 | 0 / 10 / 40 | Complete | `.claude-audit/pass1/batch-05.md` |
| 6 | audit-scanner | 50 | 0 / 27 / 23 | Complete | `.claude-audit/pass1/batch-06.md` |
| 7 | audit-scanner | 50 | 0 / 11 / 39 | Complete | `.claude-audit/pass1/batch-07.md` |
| 8 | audit-scanner | 50 | 0 / 29 / 21 | Complete | `.claude-audit/pass1/batch-08.md` |
| 9 | audit-scanner | 50 | 0 / 2 / 48 | Complete | `.claude-audit/pass1/batch-09.md` |
| 10 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-10.md` |
| 11 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-11.md` |
| 12 | audit-scanner | 50 | 0 / 13 / 37 | Complete | `.claude-audit/pass1/batch-12.md` |
| 13 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-13.md` |
| 14 | audit-scanner | 50 | 0 / 7 / 43 | Complete | `.claude-audit/pass1/batch-14.md` |
| 15 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-15.md` |
| 16 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-16.md` |
| 17 | audit-scanner | 50 | 1 / 6 / 43 | Complete | `.claude-audit/pass1/batch-17.md` |
| 18 | audit-scanner | 50 | 1 / 14 / 35 | Complete | `.claude-audit/pass1/batch-18.md` |
| 19 | audit-scanner | 50 | 0 / 41 / 9 | Complete | `.claude-audit/pass1/batch-19.md` |
| 20 | audit-scanner | 50 | 0 / 5 / 45 | Complete | `.claude-audit/pass1/batch-20.md` |
| 21 | audit-scanner | 50 | 0 / 7 / 43 | Complete | `.claude-audit/pass1/batch-21.md` |
| 22 | audit-scanner | 50 | 0 / 13 / 37 | Complete | `.claude-audit/pass1/batch-22.md` |
| 23 | audit-scanner | 50 | 0 / 6 / 44 | Complete | `.claude-audit/pass1/batch-23.md` |
| 24 | audit-scanner | 50 | 0 / 3 / 47 | Complete | `.claude-audit/pass1/batch-24.md` |
| 25 | audit-scanner | 50 | 0 / 6 / 44 | Complete | `.claude-audit/pass1/batch-25.md` |
| 26 | audit-scanner | 50 | 0 / 3 / 47 | Complete | `.claude-audit/pass1/batch-26.md` |
| 27 | audit-scanner | 50 | 0 / 5 / 45 | Complete | `.claude-audit/pass1/batch-27.md` |
| 28 | audit-scanner | 50 | 0 / 6 / 44 | Complete | `.claude-audit/pass1/batch-28.md` |
| 29 | audit-scanner | 50 | 0 / 13 / 37 | Complete | `.claude-audit/pass1/batch-29.md` |
| 30 | audit-scanner | 50 | 0 / 8 / 42 | Complete | `.claude-audit/pass1/batch-30.md` |
| 31 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-31.md` |
| 32 | audit-scanner | 50 | 0 / 5 / 45 | Complete | `.claude-audit/pass1/batch-32.md` |
| 33 | audit-scanner | 50 | 0 / 2 / 48 | Complete | `.claude-audit/pass1/batch-33.md` |
| 34 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-34.md` |
| 35 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-35.md` |
| 36 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-36.md` |
| 37 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-37.md` |
| 38 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-38.md` |
| 39 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-39.md` |
| 40 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-40.md` |
| 41 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-41.md` |
| 42 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-42.md` |
| 43 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-43.md` |
| 44 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-44.md` |
| 45 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-45.md` |
| 46 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-46.md` |
| 47 | audit-scanner | 50 | 0 / 6 / 44 | Complete | `.claude-audit/pass1/batch-47.md` |
| 48 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-48.md` |
| 49 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-49.md` |
| 50 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-50.md` |
| 51 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-51.md` |
| 52 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-52.md` |
| 53 | audit-scanner | 50 | 0 / 3 / 47 | Complete | `.claude-audit/pass1/batch-53.md` |
| 54 | audit-scanner | 50 | 0 / 43 / 7 | Complete | `.claude-audit/pass1/batch-54.md` |
| 55 | audit-scanner | 50 | 0 / 11 / 39 | Complete | `.claude-audit/pass1/batch-55.md` |
| 56 | audit-scanner | 50 | 0 / 42 / 8 | Complete | `.claude-audit/pass1/batch-56.md` |
| 57 | audit-scanner | 50 | 0 / 5 / 45 | Complete | `.claude-audit/pass1/batch-57.md` |
| 58 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-58.md` |
| 59 | audit-scanner | 50 | 0 / 16 / 34 | Complete | `.claude-audit/pass1/batch-59.md` |
| 60 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-60.md` |
| 61 | audit-scanner | 50 | 0 / 1 / 49 | Complete | `.claude-audit/pass1/batch-61.md` |
| 62 | audit-scanner | 50 | 0 / 2 / 48 | Complete | `.claude-audit/pass1/batch-62.md` |
| 63 | audit-scanner | 50 | 0 / 12 / 38 | Complete | `.claude-audit/pass1/batch-63.md` |
| 64 | audit-scanner | 50 | 0 / 2 / 48 | Complete | `.claude-audit/pass1/batch-64.md` |
| 65 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-65.md` |
| 66 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-66.md` |
| 67 | audit-scanner | 50 | 0 / 0 / 50 | Complete | `.claude-audit/pass1/batch-67.md` |
| 68 | audit-scanner | 50 | 0 / 16 / 34 | Complete | `.claude-audit/pass1/batch-68.md` |
| 69 | audit-scanner | 48 | 0 / 30 / 18 | Complete | `.claude-audit/pass1/batch-69.md` |
| **Total** | | **3448** | **3 / 461 / 2984** | | |

---

## Notes for Next Pass

### For Pass 2 (structural look, file by file)

1. **Close the 44 wiring flags.** For each, name who passes the optional function in, or who reads the lookup table. Already traced by the validators: the wiring items they sampled from batches 31 to 50 are live (validator reports 4 and 5, which name `tests/review/decide/eval/fixtures/runner_fakes.py` and `tests/skills/api_error_coordinator_sim.py` among them); `src/superclaude/cli/pipeline/process.py` and `src/superclaude/cli/swarm/dispatch.py` are connected; `home_factory` in the eval runner and `target_loader` in the swarm preflight are passed in by tests only (validator report 3).
2. **Apply one rule to modules that only tests use.** Decide the 40-module `src/superclaude/cli/audit/` package as a unit. Consolidator's observation, not checked: its module names match steps of this very cleanup audit (spot-check, wiring gate, coverage; `auto_config.py` writes `.cleanup-audit.json`), so find out whether it is a planned engine for the audit or an abandoned one. `reachability.py` has no importer and no test.
3. **Record the hidden import chains before proposing any code removal**: `src/superclaude/cli/pipeline/__init__.py` imports the ten unused pipeline modules; `src/superclaude/execution/__init__.py:23-24` imports `reflection.py` and `self_correction.py`, and `src/superclaude/cli/swarm/dispatch.py:116` loads that package.
4. **Correct the four spot-check items** in the evidence: the plugin freshness hook is pinned through `docs/testing/release/plugin-drift.md:48`; `docs/testing/v5.0.0/user/D15-eval-harness.md` has four more citing files; the two `bare-review-output.md` files are different templates, not copies; only the first skip guard in `tests/cli/eval/test_exit_codes.py` is stale.
5. **Name the test pins on every REVIEW file.** The install file lists in `tests/unit/test_cli_install.py`, the folder scan in `tests/skills/test_issue_worker_agents.py`, the drift list `docs/testing/release/plugin-drift.md`, and the inventory `skills/sc-release-testing-protocol/templates/catalogue.md` (validator report 7) were often missed by evidence lines that say "only".
6. **Carry the missed readers of `PROJECT_INDEX.md`**: `src/superclaude/execution/reflection.py:321`, `README.md:225`, `src/superclaude/agents/repo-index.md:17` (validator report 6).
7. **Pick one rule for `docs/memory/reflect/deviation-patterns-*.md`.** Validator report 6 found that batches 56 and 57 treated the same kind of file differently, REVIEW in one and KEEP in the other, on the same loader line. Whether each worktree still exists needs a shell check; the scanners had no shell.
8. **Re-run "cited only by" searches across every `docs/testing/*/` folder** before judging theme 1; later manifests and "Supersedes" lines name older guides (validator report 1).
9. **List every test that reads `.dev/`** (batches 10, 32, 47, 49), since `.dev/` is outside this audit and may be cleaned separately.
10. **Check the half-connected shipped pieces of theme 11**: does anything call the `sc-bare-review` skill; should `/sc:validate-tests` keep a default target that does not exist; is the unregistered freshness hook still planned (its header says "kept for v1.5").
11. **Confirm that the features named in Pattern 7 are gone**, then propose DELETE where the proof holds.
12. **Wiring search blind spot**: re-run the wiring check with a multi-line pattern over `src/superclaude/` so that split signatures in files now marked KEEP are caught (batches 18, 21, 39). One known near-miss was judged not a trigger: `src/superclaude/cli/issue_watch/record.py:494` (a mapping of functions, batch 22).

### For Pass 3 (cross-file comparison)

1. **Compare the three trees byte for byte**: `src/superclaude/` against `plugins/superclaude/` against root `agents/`, `commands/`, `skills/`. Batch 01 already counted 15 hook scripts in the plugin folder against 21 in `src/superclaude/hooks/scripts/`.
2. **Settle the plugin mirror as a whole**: `make build-plugin` is marked broken (`Makefile:607`), `plugins/superclaude/manifest/` is missing, and no reader was found for the wheel's `superclaude/_plugins` copy (`pyproject.toml:82`; batch 59).
3. **Duplicate pairs to compare and merge**: the two `release-spec-template.md` files, the two `tdd_template.md` files, `deep-research.md` against `deep-research-agent.md`, the three confidence-check copies, `src/superclaude/cli/audit/validation.py` against `spot_check.py` (same 10% sample idea), `tests/swarm/test_t2_env_contract.py` against `test_openai_compat.py`, `docs/mcp/mcp-integration-policy.md` against `docs/reference/mcp-server-guide.md`, `docs/mcp/mcp-optional-design.md` against `docs/user-guide/mcp-installation.md`, `scripts/cleanup.sh` against the `clean` target at `Makefile:73`.
4. **One source for the version number** (Pattern 8).
5. **Broken references to record**: `src/superclaude/commands/spec-panel.md:220` reads a template through a `src/` path that is not installed; `src/superclaude/cli/eval/commands.py` names a missing `eval/pty/__init__.py`; `src/superclaude/cli/vocabulary.py` names a missing `obligation_scanner.py`; `scripts/cleanup.sh` names a missing `scripts/validate_pypi_ready.py`; `docs/agents/pm-agent-guide.md` points to a path that does not exist; `src/superclaude/hooks/README.md` and `src/superclaude/scripts/README.md` state a "copy from plugins to src" rule that contradicts the project rule that `src/` is the source; `docs/eval/validation-commands.md:33` links logs that a search did not find.
6. **Folder-level decisions for the owner** (one question per folder, not per file): old `docs/testing/` version folders (68 files), root `agents/` and `commands/` (41 files), `src/superclaude/templates/modularization-template-review/` (28 files), `docs/generated/contributor-knowledge-base/` (7 files), `docs/memory/` (35 files).

### Things that are not a reason to delete (recorded so later passes do not trip on them)

- The 26 `_assumed_shape` files in the issue-watcher tests are pinned as a set (`tests/issue_watch/test_github.py:713` and `:730`); removing one breaks both tests (batch 10).
- `tests/observe/golden_release1_surface.json` is recorded against version 6.1.0 on purpose (batch 11).
- The two `audit.log` files under `docs/testing/` are deliberate records of the post-release skill, not stray logs (batch 07).
- `tests/__init__.py` has stale text but is needed as a package marker (`tests/asks/test_asks.py:22`).
- `repro/boundary_fork_repro.py` reproduces a crash whose unsafe line is still live at `src/superclaude/cli/pipeline/process.py:213` (batch 18).
