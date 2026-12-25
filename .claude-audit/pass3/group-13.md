# Group 13: Skills (Pass 3)

**Status**: Complete
**Files in group**: 392 tracked (393 on disk; the extra one is `src/superclaude/skills/sc-git-protocol/scripts/__pycache__/vcs_evidence.cpython-311.pyc`, absent from `pass1/classification.tsv`)   **Profiled**: 7   **Sampled / directory-assessed**: 1 directory, 37 skill folders
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Medium

## Directory-level assessments

### `src/superclaude/skills/` (392 files, 37 skill folders, 1 root `__init__.py`)

**Purpose**: source of truth for installed skills. Each folder is copied whole to `~/.claude/skills/` and loaded by name.

**Correction to the group definition**: it says "about 60 skill folders". Glob `src/superclaude/skills/**/SKILL.md` returns 37, and the folder listing shows 37 folders.

**Files read with Read** (10 in this directory, 3 outside it):
- Whole: `ccsession-tag/SKILL.md`, `sc-iteration-clickup-protocol/refs/apply.md`, `sc-iteration-plan-protocol/refs/apply.md`.
- Part: `sc-reflect-protocol/refs/remediation-handoff.md` (1-75), `sc-troubleshoot-protocol/refs/remediation-handoff.md` (1-14, 63-112), `sc-auggie-review-protocol/refs/remediation-handoff.md` (1-24), `sc-spec-panel-stoprule-protocol/SKILL.md` (1-34), `sc-pm-protocol/SKILL.md` (1-30), `sc-crash-recovery/SKILL.md` (1-30), `sc-validate-tests-protocol/classification-algorithm.yaml` (1-25).
- Outside the directory: `src/superclaude/commands/spec-panel-stoprule.md` (whole), `src/superclaude/commands/spec-panel.md` (1-27, 254-269), `tests/commands/test_workflow_command.py` (18-77).
- All 37 `SKILL.md` files were also searched by grep for every `refs/`, `rules/`, `templates/`, `scripts/`, `data/`, `panels/`, `hooks/`, `evals/` path they name (795 matches), and that list was compared with the folder listing.

**Health**: good. Answers to the five group questions:

1. **Skill folders without `SKILL.md`**: 0 of 37.
2. **Skills no command activates and no document names**: 0.
   - 33 skills are activated by a command file (grep `sc[:-]<name>` in `src/superclaude/commands/`).
   - `ccsession-tag` has no command by design. Its `SKILL.md:8-13` says it is retired and kept only so the installer ships the folder.
   - `sc-crash-recovery` has no command. It is loaded on its description and is named by tests and developer docs: grep `crash-recovery` in `tests/**/*.py`, `docs/developer-guide/`, `docs/reference/` gives 24 hits in 9 files, for example `tests/unit/test_crash_recovery_bootstrap.py`.
   - `confidence-check` is named by `commands/agent.md` and `commands/reflect.md`.
   - `sc-bare-review` is already tracked in Pass 2 (FLAG, stale caller list).
3. **Copies of another skill's files**: no byte-identical file is shared between two skills. `exact-duplicates.md` lists skill files only against the `plugins/` mirror (Group for the mirror), the empty `__init__.py` family, and one copy inside `src` (finding F1). The nearest cross-skill families are in the matrix; the only real one is the remediation-handoff trio (finding F2).
4. **Ref files their own `SKILL.md` never names**: most are named one hop away, by a ref or by the skill's own script (table below). Two stay unnamed by any skill, command or agent file checked (findings F4 and F5).
5. **Spec-panel family**: see the next section.

**Ref files not named by their own `SKILL.md`, and who names them instead**

| File(s) | Named by | Verdict |
|---|---|---|
| `sc-cleanup-audit-protocol/rules/*.md` (5) | `SKILL.md:67` names the `rules/` folder only; `dynamic-use-checklist` is named by `rules/pass1-surface-scan.md:90` and `rules/verification-protocol.md:23`; all five by `tests/unit/test_cli_install.py:193-197` | KEEP (named by folder) |
| `sc-cleanup-audit-protocol/templates/batch-report.md`, `pass-summary.md` | `agents/audit-analyzer.md:143`, `audit-comparator.md:116`, `audit-consolidator.md:25,38,128` | KEEP |
| `sc-cleanup-audit-protocol/templates/finding-profile.md` | only `tests/unit/test_cli_install.py:201` | FLAG (F5) |
| `sc-cli-eval-protocol/templates/*` | `refs/run-pipeline.md`, `refs/create-pipeline.md` | KEEP |
| `sc-crash-recovery/scripts/parse_session_log.py` | `refs/investigators.md` | KEEP |
| `sc-decide-protocol/refs/rubric.md`, `refs/roles/*.md`, `templates/card.json`, 7 of 8 `panels/*.json` | `refs/stages.md` and `src/superclaude/cli/review/decide/pipeline/{resolve,cards,claims,debate,quick,run,sensitivity,blindread}.py` | KEEP |
| `sc-decide-protocol/panels/golden-resolution.json` | tests only | FLAG (F4) |
| `sc-git-protocol/refs/{branch,commit,status,submodule}.md` | `SKILL.md:37-46,108` by bare name | KEEP |
| `sc-implement-protocol/scripts/*.py` | `refs/managed-workspace.md`, `refs/unattended.md` | KEEP |
| `sc-issue-protocol/data/estimate-table.json` | `refs/claim.md`, `refs/estimate.md`, `src/superclaude/cli/estimate/estimate_table.py` | KEEP |
| `sc-iteration-plan-protocol/data/*`, `templates/**`, `scripts/lib/*` | loaded by `scripts/iterplan.py` and `scripts/lib/*.py` through `SKILL_BASE / "data"` and `SKILL_BASE / "templates"` (for example `lib/handoffs.py:21-22`, `lib/intake.py:374`) | KEEP (not every one of the 18 templates was traced to a loader line) |
| `sc-pr-submit-protocol/scripts/collect-conflict-evidence.sh`, `set-draft-state.sh` | `refs/conflict-intent.md`, `refs/merge-guard.md`, `src/superclaude/pr_submit/merge_guard.py` | KEEP |
| `sc-spec-panel-stoprule-protocol/refs/canaries.json` | `SKILL.md` (bare name), `scripts/stoprule.py` | KEEP |
| `sc-troubleshoot-protocol/refs/calibrator-eval-cases.md` | `confidence-check/SKILL.md:20`, `refs/hypothesis-card-template.md`, `tests/troubleshoot/test_calibrator_eval_cases.py` | KEEP |
| `sc-validate-tests-protocol/classification-algorithm.yaml` | `commands/validate-tests.md`, `tests/unit/test_cli_install.py` | KEEP; rides with the Pass 2 decision on this skill |
| `sc-auggie-review-protocol/evals/evals.json`, `sc-bare-review/refs/templates/bare-review-output.md` | nobody | Already tracked in Pass 2 |

**Cross-skill file dependencies (one skill reads another skill's file; every target exists in the folder listing)**

| Source | Target | Status |
|---|---|---|
| `confidence-check/SKILL.md:20` | `sc-troubleshoot-protocol/refs/calibrator-eval-cases.md` | OK |
| `sc-impact-protocol/SKILL.md:47` | `sc-reflect-protocol/refs/runtime-surface.md` | OK |
| `sc-pr-submit-protocol/SKILL.md:347` | `sc-workflow-protocol/scripts/remediate.py` | OK |
| `sc-release-protocol/SKILL.md:11` | `sc-release-testing-protocol/scripts/record.sh`, `sc-pr-submit-protocol/scripts/poll-ci-checks.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` | OK |
| `sc-release-pipeline-protocol/SKILL.md:21` | `sc-release-protocol/scripts/release.sh` | OK |
| `sc-recommend/SKILL.md:44-46` | `refs/HOW-WE-WORK.md` in the skill folder (exists only in the `plugins/` copy), then `src/superclaude/core/HOW-WE-WORK.md` | OK by design (ordered fallback list) |

**Repo rule 3 (no hardcoded checkout paths to other primitives)**: no violation found. Grep `src/superclaude/(skills|commands|agents|core|hooks)/` in `src/superclaude/skills/**/*.md` returns 26 lines. Each is a labelled in-checkout fallback after the installed path, maintainer documentation about editing the source, or example text.

### Spec-panel family

Of the items the group question lists, only one skill and two commands exist:

- **Exist**: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/` (4 files), `src/superclaude/commands/spec-panel.md`, `src/superclaude/commands/spec-panel-stoprule.md`.
- **Do not exist** in `src/` or `plugins/`: skills `sc-diffgate` and `sc-review-ledger`; commands `spec-panel-armb`, `spec-panel-diffgate`, `spec-panel-ledger`, `spec-panel-ponytail`.
  - Glob `{src,plugins}/superclaude/commands/spec-panel*.md` returns 4 files: the two commands in each tree.
  - Grep `sc-diffgate|sc-review-ledger` in `src`, `plugins`, `tests`, `docs`, `scripts` returns 0.
- **Remnants of the retired arms**: `tests/skills/fixtures/stoprule/spec-panel-armb-base.md` (read by `tests/skills/test_spec_panel_stoprule.py:24`) and `tests/skills/test_spec_panel_diffgate_fold.py`. The second name indicates the diff-gate arm was folded into `spec-panel.md`; I did not read that test.
- **The stoprule arm is live**:
  - activated by `commands/spec-panel-stoprule.md:14`;
  - consumed by product code at `src/superclaude/cli/review/ledger.py:479` (maps a stoprule report into the typed ledger);
  - tested by `tests/skills/test_stoprule_script.py`, `tests/skills/test_spec_panel_stoprule.py`, `tests/skills/test_spec_panel_stoprule_unattended.py`, `tests/review/test_review_stoprule_roundtrip.py`;
  - shipped in the plugin mirror, where 4 of 4 files are identical per `exact-duplicates.md`.
- **Overlap**: the skill does not overlap `spec-panel`; it holds only the script procedure. The duplication sits in the command file (finding F3).

## Profiles

### F1. `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`

| Field | Value |
|---|---|
| What it does | Task-file template that `/sc:workflow` uses to write a plan. |
| Nature | Skill reference file (Markdown template). |
| References | `sc-workflow-protocol/SKILL.md:73`, `refs/quality-gates.md:18`, `src/superclaude/cli/eval/suites/workflow_after_merge_rule.yaml:4`, `tests/skills/test_workflow_criteria_citation.py:20,120`, `tests/skills/test_workflow_launch_context.py:3,20`, `tests/unit/test_cli_install.py:289,334,421`. |
| Similar files | `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`: IDENTICAL (hash group `49a30ced5d71` in `exact-duplicates.md`, 59 lines). The plugin copy is a third identical copy. |
| Superseded? | No. Two live copies of one text inside `src/`. |
| Currently used? | Yes. The skill names the `refs/` copy; `tests/commands/test_workflow_command.py:18-24` builds a path to the `templates/workflow/` copy. |
| Recommendation | FLAG. One text is authored in two places in the source tree. Action: pick one as source and either generate the other at install time or add a byte-equality test. Settling evidence: whether a test already asserts the two are equal. Lines 18-77 of `test_workflow_command.py` do not; the rest of that file and `tests/unit/test_cli_install.py:289-421` were not read. |

### F2. `refs/remediation-handoff.md` in three skills

| Field | `sc-reflect-protocol` | `sc-troubleshoot-protocol` | `sc-auggie-review-protocol` |
|---|---|---|---|
| What it does | Hands reflect's deviations to `sc:workflow` to build a plan the user runs with `/sc:implement`. | Same chain for a troubleshoot fix (`--fix`). | Same chain after a review, with a design step first. |
| Nature | Skill reference file. | Skill reference file. | Skill reference file. |
| References | Own `SKILL.md` (7 mentions). | Own `SKILL.md` (4 mentions). | Own `SKILL.md` (5 mentions). |
| Similar files | The other two. | The other two. | 28% with reflect, 32% with troubleshoot (computed). |
| Superseded? | No. | No. | No. |
| Currently used? | Yes. | Yes. | Yes. |
| Recommendation | FLAG | FLAG | FLAG |

Reflect and troubleshoot were not paired in the computed tables. From reading Phase A of both I estimate 40% overlap (estimated by reading). Parallel text: the `remediation-source.md` skeleton, the flatten rule, the `Skill sc:workflow-protocol ... --depth standard --handoff none` step, the `--output` ban, and the return-contract read.

The copies have already drifted:
- Reflect's copy follows a replaced plan package and refuses a plan whose review failed (`superseded_by`, `review_verdict`: 3 hits, step 4 at line 74).
- The troubleshoot and auggie copies have 0 hits for either word.

Action: decide whether troubleshoot and auggie need the same two guards. If so, move the shared "build source, call workflow, read contract" steps into one file that the other two cite by installed path; the cross-skill table above shows that pattern is already in use. Settling evidence: read `sc-troubleshoot-protocol/SKILL.md` Wave 6 and `sc-workflow-protocol/refs/return-contract.md` to see whether a replaced package can reach these callers.

### F3. `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` (relation to the two commands)

| Field | Value |
|---|---|
| What it does | Script-driven verdict procedure (steps S0 to S10) for the experimental `/sc:spec-panel-stoprule` review. |
| Nature | Skill protocol file. |
| References | `commands/spec-panel-stoprule.md:14,16,274`; `docs/reference/review-panel-callers.md:85`; `docs/designs/spec-panel-stoprule.md`; the tests listed above. |
| Similar files | None for the skill. Its command `commands/spec-panel-stoprule.md` (497 lines) is a clone of `commands/spec-panel.md`: about 90% identical (estimated by reading). All 22 `##` sections of `spec-panel.md` except "Review-loop prompts (hard gate)" reappear under the same headings. The clone adds "Activation", rewrites "Review Loop" (8 bullets against 7), "Usage", "Examples" and "Unattended mode". Line 18 of the clone says "its base is the 472-line Arm B `spec-panel.md`". |
| Superseded? | No. It is labelled "experimental variant" (`commands/spec-panel-stoprule.md:3`). |
| Currently used? | Yes (product code, tests, plugin mirror, as listed above). |
| Recommendation | KEEP the skill. FLAG the command pair for Group 14: about 440 lines of expert-panel text live twice, and a fix to one will miss the other. Action: owner decides whether the experiment has ended. If it stays, reduce the clone to its differing sections plus a pointer to `spec-panel.md`. Settling evidence: the experiment's status in `docs/designs/spec-panel-stoprule.md` (not read). |

### F4. `src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json`

| Field | Value |
|---|---|
| What it does | Not read. By its name and referrers it is an expected-result file for panel resolution. |
| Nature | JSON data file inside a shipped skill folder. |
| References | `tests/review/review_panel_golden.py:1`, `tests/review/test_decide_panels.py:3,33`, `tests/review/test_decide_seat_files.py:24`. Grep in `src/superclaude/cli/review/decide/**/*.py`, `skills/sc-decide-protocol/**/*.md`, `commands/decide.md`: 0. |
| Similar files | The 7 sibling panel files are named by `cli/review/decide/pipeline/resolve.py`. This one is not. |
| Superseded? | No evidence. |
| Currently used? | By tests only, as far as grep shows. |
| Recommendation | FLAG. It looks like test material shipped to users, the same pattern Pass 2 flagged for `sc-auggie-review-protocol/evals/evals.json`. Action: read the three tests. If only tests read it, move it under `tests/review/` and update the three paths. Settling evidence: a product-code loader that lists the `panels/` folder (`cli/review/decide/eval/decide_arm.py` mentions `panels/`; not read). |

### F5. `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`

| Field | Value |
|---|---|
| What it does | Not read. By name, the per-file profile template of the cleanup audit. |
| Nature | Skill template. |
| References | `tests/unit/test_cli_install.py:201` (install file list). Grep in the skill's `SKILL.md`, `commands/cleanup-audit.md`, `agents/audit-*.md`: 0. |
| Similar files | `templates/batch-report.md` in the same skill is the one the agents name. The 7-field profile is also written out in `rules/pass3-cross-cutting.md:39-49` and in the agent files. |
| Superseded? | Possibly by the inline profile tables. Not proven. |
| Currently used? | Shipped; no reader found. |
| Recommendation | FLAG. Action: either name it from `SKILL.md` or `templates/batch-report.md`, or remove it and its line in the install test. Settling evidence: grep inside `templates/*.md` and `rules/pass2-structural-audit.md` for the name (not searched). |

## Duplication Matrix

| File A | File B | Overlap % | Key Differences | Recommendation |
|--------|--------|-----------|-----------------|----------------|
| `skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` | `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` | 100% (identical) | None | FLAG (F1): single source or equality test |
| `skills/sc-auggie-review-protocol/refs/remediation-handoff.md` | `skills/sc-troubleshoot-protocol/refs/remediation-handoff.md` | 32% | Auggie adds a `/sc:design` phase and an exact offer prompt; troubleshoot adds hardening-verdict gating | FLAG (F2) |
| `skills/sc-auggie-review-protocol/refs/remediation-handoff.md` | `skills/sc-reflect-protocol/refs/remediation-handoff.md` | 28% | Reflect adds headless auto-accept, a per-class table, and the replaced-package and failed-review guards | FLAG (F2) |
| `skills/sc-reflect-protocol/refs/remediation-handoff.md` | `skills/sc-troubleshoot-protocol/refs/remediation-handoff.md` | 40% (estimated by reading) | Same Phase A skeleton; different state section carried (verdict state against pipeline hardening); reflect alone has the two guards | FLAG (F2) |
| `commands/spec-panel-stoprule.md` | `commands/spec-panel.md` | 90% (estimated by reading) | Activation line, Review Loop, Usage, Examples, Unattended mode | FLAG (F3), owned by Group 14 |
| `skills/sc-crash-recovery/refs/report-template.md` | `skills/sc-reflect-protocol/refs/report-template.md` | 23% | Different reports (crash triage against reflection) | KEEP both |
| `skills/sc-crash-recovery/refs/report-template.md` | `skills/sc-troubleshoot-protocol/refs/report-template.md` | 18% | Different reports | KEEP both |
| `skills/sc-iteration-clickup-protocol/refs/apply.md` | `skills/sc-iteration-plan-protocol/refs/apply.md` | 34% | Both read in full: one writes to ClickUp with an approval line and a lock, the other writes GitHub board rows with read-back outcomes. Same word, different procedure | KEEP both |
| `skills/sc-cleanup-audit-protocol/rules/verification-protocol.md` | `skills/sc-release-split-protocol/refs/verification-protocol.md` | 3% | Unrelated content, same name | KEEP both |
| `skills/sc-workflow-protocol/refs/return-contract.md` | `skills/sc-coordinator-protocol/refs/return-contract.md` | 17% | Each skill's own contract | KEEP both |
| `skills/sc-workflow-protocol/refs/return-contract.md` | `skills/sc-iteration-plan-protocol/refs/return-contract.md` | 6% | Each skill's own contract | KEEP both |
| `skills/sc-workflow-protocol/refs/phase-templates.md` | `skills/sc-release-split-protocol/refs/phase-templates.md` | 4% | Unrelated | KEEP both |
| `skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` | `skills/sc-decide-protocol/refs/rubric.md` | 0% | Unrelated | KEEP both |
| `skills/sc-closeout-protocol/refs/result.md` | `result.md` in closeout `templates/`, iteration-clickup, iteration-plan `build/`, release-pipeline, release, release-testing (`refs/` and `templates/`) | 0% to 5% each | Name convention only | KEEP all |
| `skills/sc-iteration-plan-protocol/templates/record.md` | `skills/sc-release-testing-protocol/{refs,templates}/record.md` | 4% and 7% | Unrelated | KEEP all |
| `commands/handoff.md` | `skills/sc-coordinator-protocol/templates/handoff.md` | 34% | 39 against 21 lines; neither read | Not assessed |
| `skills/sc-iteration-plan-protocol/scripts/lib/config.py` | `skills/sc-iteration-clickup-protocol/scripts/lib/config.py` | Not computed as a pair | Neither read | Not assessed |
| 8 empty `__init__.py` under `skills/` | each other | 100% (all 0 bytes) | None | Already tracked: 3 KEEP in Pass 1 (`skills/__init__.py` and the two `scripts/lib/` markers), the rest FLAG in Pass 2 |

Paths in the matrix are under `src/superclaude/` unless written in full.

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- **FLAG** `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` and `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`: identical text authored twice in `src/` (hash group `49a30ced5d71`). Single-source it or pin equality with a test.
- **FLAG** `refs/remediation-handoff.md` in `sc-reflect-protocol`, `sc-troubleshoot-protocol`, `sc-auggie-review-protocol`: one procedure kept in three hand-edited copies (28% to 40%), already drifted. `superseded_by|review_verdict` gives 3 hits in reflect and 0 in the other two.
- **FLAG** (for Group 14) `src/superclaude/commands/spec-panel-stoprule.md`: about 90% clone of `spec-panel.md`. Owner decides whether the experiment continues; if so, cut the clone to its differences.
- **FLAG** `src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json`: named by 3 test files and by no product code or skill text searched. Likely test material in a shipped folder.
- **FLAG** `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`: named only by the install file list in `tests/unit/test_cli_install.py:201`.
- **DELETE / CONSOLIDATE / MOVE**: none. No pair met the evidence bar; the one identical pair has live readers on both sides.

## Broken References Found

None verified. Three paths that look broken in a `SKILL.md` are not:
- `sc-init-lite-protocol/SKILL.md:59,79` `refs/README.md` is a file the skill creates under `.dev/superclaude/project-guidance/`.
- `sc-reflect-protocol/SKILL.md:1296` `evals/evals.json` describes an eval workspace layout under `.dev/`.
- `sc-recommend/SKILL.md:44` `refs/HOW-WE-WORK.md` is one step of an ordered fallback list and exists in the plugin copy.

## Remaining / Not Audited

- Of 392 files, 10 were opened with Read (7 of those in part). The rest were checked by name and reference only. No script under any `scripts/` folder was read.
- **Plugin install lead, not verified**: `confidence-check/SKILL.md:20` points at `sc-troubleshoot-protocol/refs/calibrator-eval-cases.md`. The plugin mirror ships `confidence-check` but has no `sc-troubleshoot-protocol` folder (Glob `plugins/superclaude/skills/*/SKILL.md` returns 7 skills). Whether the plugin copy of `confidence-check/SKILL.md` carries the same line was not checked. Belongs to the mirror group.
- `scripts/release_prep.py` and `scripts/release_prep_write.py` at the repository root, which `sc-release-prep-protocol/SKILL.md:25-82` requires, were not confirmed to exist.
- Not every `sc-iteration-plan-protocol/templates/**` file was traced to a loader line (for example `templates/qa-report.md`, `templates/team.example.json`, `templates/prompts/prompt-qa.md`, `templates/prompts/qa-checks/plan.txt`, `templates/handoff/*.md`). The loaders build paths from the `templates` base, so a filename grep cannot settle it.
- Root-level files of `ccsession-tag/` (16 files) were not checked one by one. Its `SKILL.md` names the folder's contents in prose and the README.
- `tests/skills/test_spec_panel_diffgate_fold.py`, `docs/designs/spec-panel-stoprule.md` and the rest of `spec-panel.md` were not read.
- The 90% and 40% figures are reading estimates, not measured diffs.
- `.dev/` was not searched.

## Summary
- DELETE: 0 | CONSOLIDATE: 0 | MOVE: 0 | FLAG: 5 | KEEP: 37 skill folders (directory level) | Broken references: 0

## Notes

- The stray `sc-git-protocol/scripts/__pycache__/vcs_evidence.cpython-311.pyc` is on disk and not in the Pass 1 inventory, so it appears to be untracked. I could not run git to confirm it is ignored.
- `sc-crash-recovery/SKILL.md:4` pre-approves `Bash(~/workspace/IronClaude/.claude/skills/sc-crash-recovery/scripts/*)`, a path tied to one machine layout. It is a project `.claude/` path, not a `src/superclaude/` path, so it is outside repo rule 3 as written; recorded for the owner.
- `commands/spec-panel-stoprule.md:229` tells the agent to read `src/superclaude/examples/release-spec-template.md`. The file exists in the checkout (Glob), but the path is checkout-only in an installed command. It is an example file, not a primitive, so rule 3 does not strictly cover it. For Group 14.
- Already tracked in Pass 2 and not re-flagged: the eight `__init__.py` markers, `sc-auggie-review-protocol/evals/evals.json`, `sc-bare-review/SKILL.md` and its `refs/templates/bare-review-output.md`, `sc-reflect-protocol/refs/cost-profile.yaml`, `sc-validate-tests-protocol/SKILL.md`. `sc-iteration-plan-protocol/scripts/iterplan.py` is auto-KEEP (Pass 2: KEEP).
