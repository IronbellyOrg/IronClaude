# Consolidated report of the three audits of the code base

## In plain words

Background: three audits read the whole code base between 2026-12-23 and 2026-12-25: a first cleanup audit, a manual code review, and a three-pass cleanup audit. Together they made 1,601 statements. This report lists every statement once, merges what two audits say about the same file, re-reads the serious ones in the real files, and splits the work into 30 areas, each with its own sub-issue of issue 1703 (the cleanup audit).

What each answer does: No answer needed for this report. Each sub-issue asks its own questions; 16 of the 30 have at least one for the owner, and nothing in those areas is removed before the answer.

Risks: only the 15 high findings of the code review and the delete, move and merge recommendations and high findings of the cleanup audits were re-read; the other statements are taken from the audits as written, and some will turn out not to be defects. The code review was done by hand because the review program `auggie` did not run, and it read the tests only as a sample. No source file was changed.

Written 2026-12-25 by one AI agent (Claude Fable 5.2) in the worktree `cleanupaudit-fable`, branch `ironbelly/cleanupaudit-fable`. The source files of that branch equal `origin/integration` at commit 46dd933c7, the commit all three audits read.

## 1. The three audits

| | Audit 1 | Audit 2 | Audit 3 |
|---|---|---|---|
| What | First cleanup audit (which files can go, move or merge) | Manual code review of the whole code base, in the format of `/sc:auggie-review` | Full three-pass cleanup audit by `/sc:cleanup-audit` |
| When | 2026-12-23 | 2026-12-25 | 2026-12-25 |
| Where | branch `origin/ironbelly/cleanup-audit`, folder `.claude-audit/pass1/` | `.dev/audits/fable-auggie-review/REVIEW-ALL.md` | `.dev/audits/fable-cleanup-audit/AUDIT-ALL.md` |
| Statements | 378: 9 delete, 93 merge sets, 232 look-at, 44 notes | 746: 660 findings (15 high, 154 medium, 459 low, 32 nit) and 86 cross-cutting observations | 477: 311 per-file statements (9 delete, 1 move, 33 high, 104 medium, 164 low) and 166 statements of its file-to-file comparison |
| Limits | One pass, by search only; nothing was read in depth | The review program did not run, so one model reviewed by hand; a second reader checked each finding; tests were sampled (61 of 1,725 files read in full) | Its own tool numbered the batches wrongly and they were re-split by hand; git history was not read |

## 2. Numbers

- Statements in: audit 1 378, audit 2 746, audit 3 477; together 1601.
- Not findings: 71 (44 notes of audit 1 that the audit itself marks 'not a recommendation', and 27 lines of audit 3 that say 'nothing found'). They are listed once in `areas/00-not-findings.md`.
- Findings: audit 1 334, audit 2 746, audit 3 450; together 1530.
- After merging: 852 entries (one entry is one file or subject inside one work area). 261 entries are named by more than one audit; the other 591 by one.
- In the 30 new work areas: 1512 statements in 841 entries. Added to three existing issues: 18 statements in 11 entries.

## 3. How the statements were merged

1. Each statement of each audit got a number (C-0001 to C-1601). The numbers are stable: `tools/parse.py` reads the three audits in a fixed order.
2. Each statement was put in exactly one work area: by an explicit entry for statements that name several files or none (`tools/areas.py`, table `BY_NUMBER`), otherwise by the path of its file.
3. Inside a work area, statements about the same file form one entry. The entry says which audits name the file and whether they agree. Nothing was dropped when two audits said the same: both statements stay, side by side, under one heading.
4. Agreement is stated per entry: 'agree' when audits 1 and 3 recommend the same thing, 'disagree' when one says delete, move or merge and the other does not, and for the code review either 'different faults, no conflict' or 'decide the file first' when a cleanup audit would remove the file the review wants fixed.
5. A check at the end of `tools/build.py` proves that every number appears exactly once in the area files.

## 4. What was re-read in the real files

Already fixed on `origin/integration`: nothing. The branch was fetched on 2026-12-25 and is still at commit 46dd933c7, the commit the audits read, so no finding can have been fixed since.

Tags over all findings: VERIFIED 153, UNVERIFIED 13, NOT RE-READ 1364.

### 4.1 The 15 high findings of the code review: all 15 VERIFIED

| Statement | File | What the re-read showed |
|---|---|---|
| C-0379 (cli H1) | `src/superclaude/cli/eval/commands.py:1478` | VERIFIED: `cli/eval/commands.py:1383-1389` returns exit code 0 with empty output, line 1478 passes an empty expect list, `cli/eval/runner.py:419` scores an empty list as PASS, and the warning at 1891 is skipped with `--json`. |
| C-0380 (cli H2) | `src/superclaude/cli/eval/commands.py:1836` | VERIFIED: `cli/eval/commands.py:1783-1794` narrows the list to the `--eval` selection and 1834-1838 hands that narrowed list and `~/.claude/settings.json` to the coverage gate. Open issue 562 reproduced the exit code 2 on 16 of 17 suites. |
| C-0381 (cli H3) | `src/superclaude/cli/install_mcp.py:284` | VERIFIED: `cli/install_mcp.py:31` points at the `main` branch of a third-party repository and lines 278-289 download it with curl; no version pin and no checksum in between. |
| C-0382 (cli H4) | `src/superclaude/cli/reflect/commands.py:431` | VERIFIED: `cli/reflect/commands.py:431-432` leaves for tmux before any dry-run check, and the inner command built at 529-573 appends no `--dry-run`, `--print-command` or `--fix` word. |
| C-0383 (cli H5) | `src/superclaude/cli/reflect/commands.py:597` | VERIFIED: `cli/reflect/commands.py:595-600` reads `.reflect-exitcode`; the file is written at line 524 and nothing in the file removes it before a launch (no `unlink` in the file). |
| C-0384 (cli H6) | `src/superclaude/cli/reflect/ensemble.py:789` | VERIFIED: `cli/reflect/ensemble.py:557-561` fills the scorer result with the score, the report path and the status only, so the counts and the three load-bearing flags used at 446-462 and written at 787-830 keep their empty defaults. |
| C-0385 (cli H7) | `src/superclaude/cli/swarm/commands.py:1073` | VERIFIED: `cli/swarm/commands.py:1073` pastes the target with a plain `replace`; `wrap_target_with_delimiters` and `_neutralize_bypass` appear only at their definitions (`cli/swarm/preflight.py:1311, 1339, 1370`) and in the export list (2120). |
| C-0386 (cli H8) | `src/superclaude/cli/swarm/commands.py:1362` | VERIFIED: `cli/swarm/commands.py:1362` starts the detached session with `cwd=output_path`, and line 1769 stores the target path as typed (`str(target_path)`). |
| C-0387 (cli H9) | `src/superclaude/cli/swarm/commands.py:1777` | VERIFIED: `cli/swarm/commands.py:1777-1778` launches the detached run and returns; the code that applies the other options starts at line 1780, after the return. |
| C-0388 (cli H10) | `src/superclaude/cli/swarm/commands.py:1877` | VERIFIED: `cli/swarm/commands.py:1875-1878` passes only the command-line `output_dir` to preflight; `state_output_dir` (1904-1909) is set only when preflight wrote a manifest, and every later step is guarded by it (1975, 2159, 2266). |
| C-0389 (cli H11) | `src/superclaude/cli/swarm/commands.py:2721` | VERIFIED: `cli/swarm/commands.py:2688, 2721-2722` take the merge mode and recipe from the job that `resume_mode` rebuilds (`cli/swarm/preflight.py:1914` onward), and that function passes no merge mode or status policy when it builds the job. |
| C-0390 (cli H12) | `src/superclaude/cli/user_settings_defaults.json:41` | VERIFIED: `cli/user_settings_defaults.json:41` enables the plugin and lines 52-56 give its marketplace as a plain GitHub source with no ref and no sha. |
| C-0696 (src-python H1) | `src/superclaude/hooks/scripts/launch-level-guard.sh:600` | VERIFIED: `hooks/scripts/launch-level-guard.sh:600` matches the base name `orca` only and the send/ask pattern at line 645 is written for `orca`; the file never names `orca-ide`, while `cli/sweep/probes.py:68` makes `orca-ide` the default program. |
| C-0697 (src-python H2) | `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:15` | VERIFIED: `skills/sc-crash-recovery/scripts/bootstrap_scan.sh:13-16` stores the text after `--since` unchecked and lines 16, 60 and 126 use it inside `$(( ... ))`. The command execution itself was not run for this report. |
| C-0874 (primitives H1) | `src/superclaude/agents/rf-qa-qualitative.md:4` | VERIFIED: `agents/rf-qa-qualitative.md:4` sets `permissionMode: bypassPermissions` and the tool list from line 5 includes Write, Edit and Bash. |

### 4.2 Delete, move and merge recommendations and the high findings of the two cleanup audits

89 more entries are plugin files that audit 1 found byte-identical to their source; all were compared again and are still identical (VERIFIED), and they are not repeated in this table.

| Area | File or subject | Audits and grades | Result |
|---|---|---|---|
| 01 | `tests/cli/eval/test_validation_commands.py` | 3: high | UNVERIFIED: Line 27 defines `EVIDENCE_ROOT`. The dead links in the document it guards were not checked. |
| 01 | `tests/cli/eval/test_panel_slots.py` | 3: move | VERIFIED: Line 27 imports `superclaude.cli.review.panel` and line 30 reads a design file under `.dev/designs/`. One other file names it: `tests/ci_support/timings.json`. The target folder `tests/cli/review/` does not exist; `tests/cli/reflect/` does. |
| 03 | `tests/swarm/test_bare_review_golden_regen.py` | 3: high | VERIFIED: Lines 57-65 build the path of `src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py`, which does not exist. |
| 03 | `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-01-m.md` | 1: merge candidate | VERIFIED: the files of the set are still byte-identical. |
| 03 | `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-02-m.md` | 1: merge candidate | VERIFIED: the files of the set are still byte-identical. |
| 05 | `tests/audit/test_evidence_bound_tb_add_8.py` | 3: high | VERIFIED: Lines 12-13 cite `src/superclaude/skills/task-builder/SKILL.md`, a folder that does not exist. |
| 05 | `tests/audit/fixtures/broken_registry.py` | 3: delete candidate | VERIFIED: The only 2 hits are test method names in `tests/audit/test_eval_wiring_multifile.py:239` and `tests/audit/test_wiring_gate.py:375`; both tests build their own file in a temporary folder. |
| 05 | `tests/audit/fixtures/consumer.py` | 3: delete candidate | VERIFIED: It imports `.unwired_callable`. `tests/audit/test_wiring_gate.py:273` writes its own `consumer.py` into a temporary folder; no test loads this file. `tests/audit/fixtures/unwired_callable.py:19` names it in a comment. |
| 06 | `src/superclaude/cli/pipeline/validation_text.py` | 1: delete candidate | VERIFIED: Search for `validation_text`: the only hits are another function, `render_validation_text`, in `cli/audit/validation_output.py` and its test. |
| 06 | `src/superclaude/cli/vocabulary.py` | 1: delete candidate | VERIFIED: Search for an import of `vocabulary` or the path `cli/vocabulary`: 0 hits. Audit 1 says delete, audit 3 says look at; the facts are the same. |
| 10 | `src/superclaude/cli/recommend/models.py` | 1: delete candidate | VERIFIED: Search for `RecommendConfig`, `recommend.models` and `recommend/models`: 0 hits; no file in `cli/recommend/` imports it. |
| 12 | `tests/pr_submit/fixtures/rereview-then-decline.json` | 1: delete candidate | VERIFIED: One hit, a comment at `tests/pr_submit/test_loop_guard.py:190` that names the scenario; no test loads the file. |
| 13 | `tests/run_ledger/fixtures/run_create_stdout.json` | 1: delete candidate, 3: delete candidate | VERIFIED: Search for `run_create_stdout`: 0 hits. |
| 13 | `src/superclaude/scripts/session-init.sh` | 3: move | VERIFIED: The file exists. 15 files name it, more than the three special cases the audit lists: `Makefile`, `CHANGELOG.md`, `src/superclaude/hooks/hooks.json`, `plugins/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/eval/suites/real.yaml`, `src/superclaude/scripts/README.md`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `tests/cli/test_install_hooks.py`, `tests/unit/test_cli_install.py` and five documents. |
| 14 | `src/superclaude/__version__.py` | 1: delete candidate, 3: delete candidate | VERIFIED: The file holds `0.4.0`; `src/superclaude/__init__.py:8` holds `6.5.0` and `pyproject.toml:7` holds a fixed version. A search for imports of this module outside `.dev/`, `.claude-audit/` and `docs/testing/` gives 0; the 3 hits for `superclaude.__version__` read the package attribute, not this file. |
| 19 | `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md` | 3: high | VERIFIED: `tests/sc-task/` does not exist. The seven YAML files and `config/tier-keywords.yaml` were not searched for one by one. |
| 21 | `src/superclaude/commands/validate-tests.md` | 3: high | VERIFIED: Line 22 names the default folder `tests/sc-task/`, which does not exist. |
| 22 | `src/superclaude/rules/core/anti_sycophancy.md` | 1: merge candidate | VERIFIED: Byte-identical (same sha256, 205 lines) to `anti_hallucination_task_completion_rules.md`. `src/superclaude/rules/core/ib_agent_core.md:291` promises anti-sycophancy rules from this file. `git log --follow` shows two commits for the file; which one holds the right text was not read. |
| 23 | `src/superclaude/examples/release-spec-template.md` | 3: high | VERIFIED: Line similarity with `src/superclaude/templates/documents/release-spec-template.md` measured at 99% (269 against 265 lines). `src/superclaude/commands/spec-panel.md:220` and `spec-panel-stoprule.md:229` read it by a `src/superclaude/` path. |
| 23 | `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md` | 3: high | VERIFIED: Lines 8 and 91 tell the reader to open `Docs_product/DOCUMENTATION_CONTENT_SPEC.md`; no tracked file has that name. |
| 23 | `src/superclaude/templates/modularization-template-review/claim-evidence-matrix_template.md` | 3: high | VERIFIED: Lines 23 and 25 name a `persona-agent` skill; `src/superclaude/skills/persona-agent` does not exist. |
| 23 | `src/superclaude/templates/modularization-template-review/qa-acceptance-methodology-audit_template.md` | 3: high | VERIFIED: Lines 23 and 26 name a `persona-agent` skill; `src/superclaude/skills/persona-agent` does not exist. |
| 23 | `src/superclaude/templates/modularization-template-review/qa-research-gap_report_template.md` | 3: high | VERIFIED: Lines 5 and 23 name the `task-builder` skill; `src/superclaude/skills/task-builder` does not exist. `src/superclaude/cli/install_templates.py` still installs the folder. |
| 23 | `src/superclaude/templates/modularization-template-review/qa-source-fidelity_template.md` | 3: high | VERIFIED: Line 24 cites a file under `skills/task/`; no such skill folder exists in the source. |
| 23 | `src/superclaude/templates/modularization-template-review/qa-ta[removed: looked like a secret].md` | 3: high | VERIFIED: Lines 5 and 22 name the `task-builder` skill, which is not in the source. |
| 23 | `src/superclaude/templates/modularization-template-review/qa-ta[removed: looked like a secret].md` | 3: high | VERIFIED: Lines 5 and 23 name the `task-builder` skill, which is not in the source. |
| 23 | `src/superclaude/templates/modularization-template-review/qa-ta[removed: looked like a secret].md` | 3: high | VERIFIED: Lines 5 and 23 name the `task-builder` skill, which is not in the source. |
| 23 | `src/superclaude/templates/modularization-template-review/research-notes_template.md` | 3: high | VERIFIED: Lines 5 and 22 name the `task-builder` skill, which is not in the source. |
| 23 | `src/superclaude/templates/modularization-template-review/synthetic-dnsp-finding.contract` | 3: high | UNVERIFIED: Lines 3 and 52 name the `task-builder` skill, which is not in the source. The 'byte-exact copy' claim could not be checked, as the audit itself says. |
| 23 | `src/superclaude/templates/modularization-template-review/web-research_template.md` | 3: high | VERIFIED: Lines 5 and 22 name the `task-builder` skill, which is not in the source. |
| 23 | `src/superclaude/templates/workflow/03_component_authoring_template.md` | 3: high | UNVERIFIED: Lines 22 and 91 name `IronFlow`. Whether that component system is planned was not checked. |
| 24 | `scripts/build_superclaude_plugin.py` | 3: high | VERIFIED: Line 18 sets the manifest folder to `plugins/superclaude/manifest`, which does not exist. `VERSION` holds `3.7` and line 25 reads it. `Makefile:607-608` already calls both targets broken. |
| 25 | `agents/sc-socratic-mentor.md` | 3: high | VERIFIED: Lines 157 and 266-268 name `/sc:socratic-clean-code`, `/sc:socratic-patterns` and `/sc:socratic`; `src/superclaude/commands/` has no socratic command. |
| 25 | `skills/confidence-check/confidence.ts` | 1: merge candidate | VERIFIED: Byte-identical to `plugins/superclaude/skills/confidence-check/confidence.ts`. |
| 26 | `POST-REFLECT-TASK.md` | 3: high | UNVERIFIED: The file is at the repository root and line 6 says status Blocked. Its dead links and whether the follow-up task still needs it were not checked. |
| 26 | `SECURITY.md` | 3: high | VERIFIED: The file never names this project (0 hits for `ironbelly` or `ironclaude`); lines 178-181 list 4.1.x as supported and lines 840-842 say version 4.1.5, last updated December 2024. The contact lines were not re-read one by one. |
| 26 | `package.json` | 3: high | VERIFIED: Version `4.1.7`; lines 6, 7 and 12 name `bin/install.js`, `bin/update.js` and `bin/`; there is no `bin/` folder. |
| 26 | `return-contract.yaml` | 3: delete candidate | UNVERIFIED: The root file exists and is a step list of the removed `cli-portify` command. A name search cannot show that nothing reads it (165 files name a `return-contract.yaml` of some output folder), so 'no reader' rests on the audits' narrower searches only. |
| 26 | `superclaude` | 3: delete candidate | VERIFIED: A two-line wrapper (`uv run superclaude "$@"`). Search for `./superclaude` as a command: 0 hits. |
| 27 | `scripts/cleanup.sh` | 3: delete candidate | VERIFIED: Search for `cleanup.sh` as a file name: 0 hits. `scripts/validate_pypi_ready.py`, which it calls, does not exist. |
| 27 | `scripts/githubhttps.sh` | 1: delete candidate, 3: delete candidate | VERIFIED: Search for `githubhttps` outside `.dev/`, `.claude-audit/` and `docs/testing/`: 0 hits. |
| 29 | `docs/agents/pm-agent-guide.md` | 3: high | VERIFIED: Line 5 points at `superclaude/agents/pm-agent.md`, a path that does not exist (the file is under `src/superclaude/agents/`). The three 'auto' claims were not checked. |
| 29 | `docs/designs/prd-spec-flag.md` | 3: high | VERIFIED: The document describes a `superclaude prd` command; `src/superclaude/cli/prd` does not exist. |
| 29 | `docs/designs/spec-panel-review-loop.md` | 3: high | VERIFIED: Line 3 says 'Design only (nothing implemented)' while `src/superclaude/commands/spec-panel.md` and the stop-rule skill exist. |
| 29 | `docs/dev/migration-skill.md` | 3: high | UNVERIFIED: Lines 3-6 describe the bare-review migration in the present tense. Whether the legacy scripts are gone everywhere was not checked beyond `t2_normalize.py`, which is gone. |
| 29 | `docs/developer-guide/git-standards-protocols.md` | 3: high | UNVERIFIED: The file links other documents by relative paths such as `../10_development_process.md` (line 52). The six missing targets were not checked one by one. |
| 29 | `docs/generated/contributor-knowledge-base/contributor-workflow.md` | 3: high | VERIFIED: Line 32 gives the command `make dev`; the Makefile has no `dev` target. |
| 29 | `docs/mcp/mcp-optional-design.md` | 3: high | UNVERIFIED: The section 'PM Agent Without MCPs' starts at line 57. The claims about missing folders and the Japanese headings were not checked. |
| 29 | `docs/memory/reflect/deviation-patterns-issue-1062.md` | 3: high | VERIFIED: Line 9 points at `.dev/reflect/pre-designSpec-20261211174528/REPORT.md`, which is not in this checkout. Whether the worktree is retired was not checked. |
| 29 | `docs/memory/reflect/deviation-patterns-issue-610.md` | 3: high | UNVERIFIED: Line 4 points at a report under `.dev/reflect/pre-issue-610-20261126032134/`. Its absence and the state of the worktree were not checked. |
| 29 | `docs/swarm/post-release-metrics.md` | 3: high | UNVERIFIED: `docs/swarm/README.md` does not name the file. The unfilled placeholders and the two dead citations were not found by a pattern search and were not read. |
| 29 | `docs/Templates/__init__.py` | 1: delete candidate, 3: delete candidate | VERIFIED: Search for `docs/Templates` and `docs.Templates`: 0 hits. |
| 29 | `docs/swarm/lens-contribution-policy.md` | 1: delete candidate | VERIFIED: Nothing links to this pointer page (0 hits for `swarm/lens-contribution-policy`). The audits disagree: audit 1 would delete the pointer, audit 3 would keep the path and move the real document onto it. Audit 3's reason for keeping it is wrong in one detail: `docs/swarm/release-notes-v1.md:271` links the `docs/dev/` copy, not this file. |
| 29 | `docs/dev/lens-contribution-policy.md` | 3: move | VERIFIED: The file exists. Four files name it: `docs/swarm/lens-contribution-policy.md`, `docs/swarm/oq-resolutions.md`, `docs/swarm/release-notes-v1.md` and `src/superclaude/cli/swarm/lenses/__init__.py:89`. |
| 29 | `docs/developer-guide/documentation-index.md` | 3: merge candidate | UNVERIFIED: Both files exist; measured line similarity with `docs/developer-guide/README.md` is 4%, against the audit's estimate of about 55%. Treat this as a look-at item, not a merge, until someone reads both. |
| 29 | `docs/reference/common-issues.md` | 3: merge candidate | UNVERIFIED: Both files exist; measured line similarity with `docs/reference/troubleshooting.md` is 34%, against the audit's estimate of about 60%. The merge was not tested by a full read. |

12 rows of this table are UNVERIFIED. Each carries the tag UNVERIFIED in its area file and in the findings list of its sub-issue.

## 5. Where the audits disagree

| Area | File | What each says | What the re-read showed |
|---|---|---|---|
| 05 | `tests/audit/fixtures/consumer.py` | audits 1 and 3 disagree: audit 1 says look at, audit 3 says delete | It imports `.unwired_callable`. `tests/audit/test_wiring_gate.py:273` writes its own `consumer.py` into a temporary folder; no test loads this file. `tests/audit/fixtures/unwired_callable.py:19` names it in a comment. |
| 06 | `src/superclaude/cli/pipeline/validation_text.py` | audits 1 and 3 disagree: audit 1 says delete, audit 3 says look at | Search for `validation_text`: the only hits are another function, `render_validation_text`, in `cli/audit/validation_output.py` and its test. |
| 06 | `src/superclaude/cli/vocabulary.py` | audits 1 and 3 disagree: audit 1 says delete, audit 3 says look at; the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays | Search for an import of `vocabulary` or the path `cli/vocabulary`: 0 hits. Audit 1 says delete, audit 3 says look at; the facts are the same. |
| 10 | `src/superclaude/cli/recommend/models.py` | audits 1 and 3 disagree: audit 1 says delete, audit 3 says look at | Search for `RecommendConfig`, `recommend.models` and `recommend/models`: 0 hits; no file in `cli/recommend/` imports it. |
| 12 | `tests/pr_submit/fixtures/rereview-then-decline.json` | audits 1 and 3 disagree: audit 1 says delete, audit 3 says look at | One hit, a comment at `tests/pr_submit/test_loop_guard.py:190` that names the scenario; no test loads the file. |
| 26 | `return-contract.yaml` | audits 1 and 3 disagree: audit 1 says look at, audit 3 says delete; the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays | The root file exists and is a step list of the removed `cli-portify` command. A name search cannot show that nothing reads it (165 files name a `return-contract.yaml` of some output folder), so 'no reader' rests on the audits' narrower searches only. |
| 26 | `superclaude` | audits 1 and 3 disagree: audit 1 says look at, audit 3 says delete | A two-line wrapper (`uv run superclaude "$@"`). Search for `./superclaude` as a command: 0 hits. |
| 27 | `scripts/cleanup.sh` | audits 1 and 3 disagree: audit 1 says look at, audit 3 says delete; the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays | Search for `cleanup.sh` as a file name: 0 hits. `scripts/validate_pypi_ready.py`, which it calls, does not exist. |
| 29 | `docs/swarm/lens-contribution-policy.md` | the audits disagree: audit 1 would delete this pointer page; audit 3 would keep the path and move the real document onto it | Nothing links to this pointer page (0 hits for `swarm/lens-contribution-policy`). The audits disagree: audit 1 would delete the pointer, audit 3 would keep the path and move the real document onto it. Audit 3's reason for keeping it is wrong in one detail: `docs/swarm/release-notes-v1.md:271` links the `docs/dev/` copy, not this file. |

Three more differences are in the numbers, not in a recommendation: audit 3 counts 32 plugin files to bring in line and 12 drifted agents (measured: 34 and 13); it counts 38 `reuse:` lines in 9 files (measured: 41 in 10); and it estimates two document pairs as 60% and 55% alike (measured: 34% and 4%), so those two merges are treated as look-at items.

## 6. Work areas

30 new work areas and 3 existing issues. Why 30: a work area had to fit one plan and one pull request, so the cut follows the folders that one worker can hold in mind (one command line package, one family of skills, one kind of file), and four subjects that cross folders got their own area because they need one decision each (the plugin copy, the old root folders, the helper functions written many times, the release records). Fewer areas would have put more than about 130 statements or two unrelated owner decisions into one issue; more areas would have split files that must change together. No statement is in two areas.

Tier scores are the seven factors of `~/.claude/ISSUE-TIERS.md` (size, breadth, unknowns, consequence, coupling, authority, options; 0 to 3 each). One area reaches the Full template; the tests area scores Lite and was written with the Standard template, one tier up.

| No. | Work area | Statements | Entries | Priority | Type | Tier scores (sum) | Template | Sub-issue | Area file |
|---|---|---|---|---|---|---|---|---|---|
| 01 | Evaluation harness (`superclaude eval`) | 56 | 28 | High | bug | 3 1 2 1 2 1 2 (12) | Standard | not created yet | `areas/01-eval-harness.md` |
| 02 | Reflect command line (`superclaude reflect`) and its replay scripts | 21 | 10 | High | bug | 3 2 2 2 2 1 1 (13) | Standard | not created yet | `areas/02-reflect-cli.md` |
| 03 | Swarm command line, the bare-review lens and the swarm scripts | 52 | 28 | High | bug | 3 2 2 2 1 0 1 (11) | Standard | not created yet | `areas/03-swarm.md` |
| 04 | Installer, doctor, gateway install and default user settings | 38 | 17 | High | bug | 3 1 1 2 2 2 2 (13) | Standard | not created yet | `areas/04-installer-gateway.md` |
| 05 | Code package `src/superclaude/cli/audit` and its tests: keep or retire, then fix | 115 | 65 | Medium | feature | 3 1 2 1 2 2 2 (13) | Standard | not created yet | `areas/05-cli-audit-package.md` |
| 06 | Code package `src/superclaude/cli/pipeline` and its tests: keep or retire, then fix | 86 | 34 | Medium | feature | 3 2 2 1 2 2 2 (14) | Standard | not created yet | `areas/06-cli-pipeline-package.md` |
| 07 | Review engine (`src/superclaude/cli/review`, without Decide) | 24 | 18 | Medium | bug | 2 1 2 1 2 1 1 (10) | Standard | not created yet | `areas/07-review-engine.md` |
| 08 | Decide module (`src/superclaude/cli/review/decide`) and the decide skill | 41 | 24 | Medium | bug | 3 1 2 2 2 2 2 (14) | Standard | not created yet | `areas/08-decide-module.md` |
| 09 | Issue pipeline, issue watcher, estimate and coordinator packages | 39 | 28 | Medium | bug | 2 2 2 2 2 0 1 (11) | Standard | not created yet | `areas/09-issue-flow-packages.md` |
| 10 | Small command line packages: asks, observe, engine, evidence, recommend, sweep | 62 | 37 | Medium | bug | 3 2 2 1 2 0 1 (11) | Standard | not created yet | `areas/10-small-cli-packages.md` |
| 11 | The same small helper written many times (safe file writer, timestamps, hashes, git runners) | 9 | 6 | Medium | feature | 2 2 1 2 2 0 1 (10) | Standard | not created yet | `areas/11-shared-helpers.md` |
| 12 | Pull request submit package and its skill scripts | 39 | 25 | Medium | bug | 2 2 2 2 1 0 1 (10) | Standard | not created yet | `areas/12-pr-submit.md` |
| 13 | Hook scripts and the hook settings file | 39 | 19 | High | bug | 2 2 2 2 2 0 1 (11) | Standard | not created yet | `areas/13-hooks.md` |
| 14 | Small Python packages: pm_agent, execution, contracts, tools and the package root | 27 | 14 | Medium | bug | 2 2 2 1 1 0 1 (9) | Standard | not created yet | `areas/14-small-python-packages.md` |
| 15 | Skill `sc-issue-protocol` (scripts and text) | 31 | 11 | Medium | bug | 2 1 2 2 2 0 1 (10) | Standard | not created yet | `areas/15-skill-issue.md` |
| 16 | Skills for iteration planning and ClickUp | 24 | 12 | Medium | bug | 2 1 2 2 1 0 1 (9) | Standard | not created yet | `areas/16-skills-iteration.md` |
| 17 | Skills `ccsession-tag` and `sc-crash-recovery` | 18 | 8 | High | bug | 2 1 1 2 1 0 1 (8) | Standard | not created yet | `areas/17-skills-session.md` |
| 18 | Skills reflect, adversarial, auggie-review and troubleshoot | 56 | 25 | Medium | bug | 2 2 2 1 2 0 1 (10) | Standard | not created yet | `areas/18-skills-review-family.md` |
| 19 | Skills brainstorm, validate-tests, workflow, implement, task, pm, recommend, confidence-check, cli-eval | 23 | 15 | Medium | bug | 2 2 2 1 2 2 2 (13) | Standard | not created yet | `areas/19-skills-planning-family.md` |
| 20 | Skills cleanup-audit, release, release-testing, release-split, post-release, git, closeout | 33 | 18 | Medium | bug | 2 2 1 1 1 0 1 (8) | Standard | not created yet | `areas/20-skills-release-family.md` |
| 21 | Agent files and command files | 38 | 22 | High | bug | 2 2 2 2 2 2 2 (14) | Standard | not created yet | `areas/21-agents-commands.md` |
| 22 | Core files, rules, modes, MCP documents and output styles | 52 | 27 | High | bug | 2 2 2 2 2 2 2 (14) | Standard | not created yet | `areas/22-core-rules-modes-mcp.md` |
| 23 | Templates and examples | 128 | 55 | Medium | feature | 2 2 1 1 2 2 2 (12) | Standard | not created yet | `areas/23-templates-examples.md` |
| 24 | The plugin copy `plugins/superclaude` and its build: retire or regenerate | 158 | 119 | High | feature | 3 3 1 2 2 2 2 (15) | Full | not created yet | `areas/24-plugin-copy.md` |
| 25 | The old top-level `agents/`, `commands/` and `skills/` folders | 89 | 45 | Medium | feature | 2 3 1 1 2 2 1 (12) | Standard | not created yet | `areas/25-root-copies.md` |
| 26 | Files at the top of the repository, build setup and CI workflows | 53 | 16 | High | bug | 2 1 1 2 1 2 2 (11) | Standard | not created yet | `areas/26-root-build-ci.md` |
| 27 | The `scripts/` folder | 21 | 9 | Medium | feature | 1 1 1 1 0 2 1 (7) | Standard | not created yet | `areas/27-scripts-folder.md` |
| 28 | Release test records under `docs/testing` | 25 | 18 | Medium | feature | 2 2 1 2 2 2 2 (13) | Standard | not created yet | `areas/28-docs-release-records.md` |
| 29 | Documents outside `docs/testing` | 95 | 72 | Low | feature | 2 1 2 0 1 2 2 (10) | Standard | not created yet | `areas/29-docs.md` |
| 30 | Tests: unused test data, shared helpers, misplaced and weak tests | 20 | 16 | Low | feature | 2 0 1 0 2 0 1 (6) | Standard | not created yet | `areas/30-tests.md` |

Size of each area, one line:

- 01 eval-harness: large: 41 code review findings in one package (1 high, 18 medium) plus 8 cleanup items; about 2 to 3 days.
- 02 reflect-cli: medium to large: 17 code review findings (3 high, 4 medium) plus the five one-stage replay scripts; about 2 days.
- 03 swarm: large: 34 code review findings (5 high, 9 medium) plus 11 cleanup items; about 3 days.
- 04 installer-gateway: medium to large: 26 code review findings (2 high, 8 medium) plus 8 cleanup items; about 2 days.
- 05 cli-audit-package: large if kept (47 defects to fix), small if retired (remove one package and its tests after a reference search).
- 06 cli-pipeline-package: medium: one decision, then remove or fix about 26 modules and 33 test files; about 1 to 2 days.
- 07 review-engine: small to medium: 13 code review findings and 2 cleanup items; about 1 day.
- 08 decide-module: medium to large: 32 code review findings (7 medium) and 4 cleanup items; about 2 days.
- 09 issue-flow-packages: medium: 30 code review findings (4 medium) and 5 cross-file items; about 1 to 2 days.
- 10 small-cli-packages: medium: 40 code review findings (6 medium) and 9 cleanup items, most of them unread test data; about 2 days.
- 11 shared-helpers: medium: one shared helper, then replace the copies family by family; about 1 to 2 days, touches many packages.
- 12 pr-submit: medium: 28 code review findings (4 medium) and 5 cleanup items; about 1 to 2 days.
- 13 hooks: medium: 22 code review findings (1 high, 7 medium) and 8 cleanup items; about 2 days.
- 14 small-python-packages: small to medium: 18 code review findings (3 medium) and 3 cleanup items; about 1 day.
- 15 skill-issue: medium: 26 code review findings (4 medium, 7 low ones about input checks) in one skill; about 1 to 2 days.
- 16 skills-iteration: medium: 21 code review findings (8 medium) in two skills; about 1 to 2 days.
- 17 skills-session: small to medium: 18 code review findings (1 high, 6 medium) in two skills; about 1 day.
- 18 skills-review-family: medium: 37 code review findings (8 medium, 15 low ones about wording) and 11 cleanup items; about 2 days.
- 19 skills-planning-family: small to medium: 15 code review findings (5 medium) and 5 cleanup items; about 1 day.
- 20 skills-release-family: small to medium: 24 code review findings (4 medium, 4 low ones about input checks) and 4 cleanup items; about 1 day.
- 21 agents-commands: medium: 22 code review findings (1 high, 7 medium) and 13 cleanup items; about 1 to 2 days.
- 22 core-rules-modes-mcp: medium: 18 code review findings (4 medium) and 17 cleanup items, most of them about two folders nothing installs; about 1 day plus one decision.
- 23 templates-examples: medium: about 45 template files to decide in three groups, 23 code review findings (1 medium); about 1 to 2 days.
- 24 plugin-copy: large either way: retire touches 149 files, the build script, three `pyproject.toml` lines, two Makefile targets and about 60 test lines; regenerate needs a working build first.
- 25 root-copies: medium: remove three folders with the test lines that name them and one installer fallback; about half a day after the decision.
- 26 root-build-ci: medium: 26 code review findings (4 medium) and 18 cleanup items in root files and CI; about 1 to 2 days plus two owner answers.
- 27 scripts-folder: small: 9 code review findings (2 medium) and 8 cleanup items; about half a day.
- 28 docs-release-records: small to medium: one retention rule, 41 `reuse:` lines to repoint, one ignore rule; about 1 day.
- 29 docs: medium: about 70 documents to correct, merge or remove, all by reading; about 1 to 2 days.
- 30 tests: small to medium: 10 code review findings (1 medium) and 8 cleanup items; about 1 day.

## 7. Existing issues used instead of a new one

All 196 open issues were listed and searched by the main file names of each area. Three already cover a fault the audits found; their statements were added there as one comment each and are in no new issue.

| Existing issue | What it covers | Statements added | Area file |
|---|---|---|---|
| #1037 | stop-rule review script and the checkout-only template path | 11: C-0880, C-0734, C-0735, C-0736, C-0842, C-0843, C-0844, C-0866, C-1395, C-1394, C-1386 | `areas/91-existing-1037.md` |
| #562 | the eval coverage gate rejects unrelated suites | 1: C-0380 | `areas/92-existing-562.md` |
| #313 | tests must not depend on files under `.dev/` | 6: C-1570, C-1571, C-1572, C-1573, C-1574, C-1575 | `areas/93-existing-313.md` |

Open issues that touch an area without covering its findings are named in that area's sub-issue under "Related issues" and got no comment: 556, 1086, 974, 1049 and 1115 (reflect and spec-panel), 376 (adversarial rubric), 1532 (release test row for plugin drift), 1697 (remove the command files), 602 (confidence-check), 1720, 917 and 1685 (Decide), 1665, 1442 and 924.

## 8. Not verified

- Every statement tagged NOT RE-READ: all medium, low and nit findings of the code review, its 86 cross-cutting observations, and the look-at items of both cleanup audits.
- The 12 UNVERIFIED rows of table 4.2.
- Nothing was run: no test, no build, no install, no command of the product. Findings about behaviour rest on reading the code.
- Git history was not read, so 'this was planned' or 'this was removed on purpose' is unknown wherever a sub-issue asks it.
- Whether anyone installs the plugin copy, and whether Claude Code loads the old root folders on someone's machine.
- The second high finding of the code review (C-0380) is confirmed in the code; that open issue 562 is the same fault rests on reading that issue's text.
- The priorities and the picks in the sub-issues are this agent's suggestions; none is an owner decision.

## 9. Files of this report

- `.dev/audits/fable-consolidated/CONSOLIDATED.md`: this file.
- `.dev/audits/fable-consolidated/areas/`: one file per work area with every statement in full, and `00-not-findings.md`.
- `.dev/audits/fable-consolidated/issues/`: the text of each sub-issue as it was posted, the decision cards of the plugin sub-issue, the three comments for the existing issues, the closing comment for issue 1703, and `numbers.json`.
- `.dev/audits/fable-consolidated/tools/`: the scripts that built the report (`parse.py`, `areas.py`, `verified.py`, `areadata.py`, `build.py`).
- `.dev/audits/fable-consolidated/raw-records.md`: the generated file that is kept out of git, with its sha256.
