---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-docsScope-20261201-095750
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Correct the text made stale by moving the 12 `sonnet` agents to `claude-gw-tier1b` (issue 916 follow-up)

Source: ./source.md
Goal: The issue-protocol tier text, the eight cleanup-audit lines and the developer-guide paragraph no longer say the 12 moved agents carry an alias or Sonnet, the cleanup-audit guard test rejects the word Sonnet, and the reflect protocol's per-call model choices are recorded as an owner decision without being edited. No agent file, no `model:` line and no behaviour changes.

## Constraints

- Edit only: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, `src/superclaude/commands/cleanup-audit.md`, `tests/skills/test_model_alias_policy.py`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, and `.dev/issues/916/` for evidence. The only other copies of these texts are the gitignored `.claude/` mirror (refreshed by `make sync-dev`) and an installed copy under `.venv/`, which is never edited.
- Do not touch any file under `src/superclaude/agents/` or `plugins/superclaude/`, any `model:`, `effort:`, `tools:` or `permissionMode:` line, or `src/superclaude/skills/sc-reflect-protocol/SKILL.md`.
- No picker id (for example `claude-gw-tier1b`) and no undated native model id (for example `claude-sonnet-5-5`) is written into the cleanup-audit files or the developer guide: `test_tier_ids_appear_only_in_allowed_paths` rejects picker ids outside `src/superclaude/skills/sc-issue-protocol/`, `src/superclaude/skills/ccsession-tag/`, the agent folder and two data folders.
- This branch is `clayphi/issue-916-docs`, local only. Nothing is pushed, no pull request is opened and nothing is merged until pull request 1020 is merged; the branch `clayphi/issue-916-tiers` is not modified.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`) because this workstation's global git ignore otherwise breaks `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`; use `uv run --with ruff pytest` for any test that calls `python -m ruff`, because `.venv` has no `ruff` module.
- Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` writes there and `make verify-sync` must pass.

## Phase 1: Correct the issue-protocol tier text

## Task 1: Rewrite the picker-id paragraph in `refs/tiers.md`

Edit the paragraph of `src/superclaude/skills/sc-issue-protocol/refs/tiers.md` that begins "Within the scope of `tests/skills/test_model_alias_policy.py`, the issue workers and the issue judges are the files that pin a picker ID" (line 68 at the time of writing; locate it by that text). First read `tests/skills/test_model_alias_policy.py` (the allow-lists `ISSUE_WORKER_PINS` and `OWNER_MODEL_PINS`, `test_frontmatter_model_is_an_alias_when_present` and the rule for ordinary agents) and the `model:` line of the agent files, then rewrite the paragraph so it says only what is true: the six issue workers and judges pin a picker ID on purpose, the 12 agents named in `./source.md` (audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator, confidence-calibrator, eval-docs-loader, eval-run-reporter, evidence-validator, reflect-reviewer, reuse-auditor, workflow-reviser) pin `claude-gw-tier1b`, the two owner exceptions `auggie-reviewer` and `eval-suite-author` name `opus`, the other agent files say `inherit`, and the skill and command files that have a frontmatter `model:` line name an alias. Keep the rest of the file as it is. Run `make sync-dev` after the edit.

Acceptance criteria:
- The paragraph in `src/superclaude/skills/sc-issue-protocol/refs/tiers.md` names the six issue workers and judges, the 12 agents above with `claude-gw-tier1b`, the two `opus` owner exceptions and the `inherit` agents, and no longer says that only the issue workers and judges pin a picker ID.
- Each count and name in the paragraph matches the live agent files: `grep -h "^model:" src/superclaude/agents/*.md | sort | uniq -c` shows 12 lines with `claude-gw-tier1b` plus the three issue-worker and three issue-judge pins, two `opus`, and the rest `inherit`; the task output records that command's output in `./artifacts/t1-model-lines.txt`.
- The tests that read this file still pass: the tests found with `grep -rln "sc-issue-protocol/refs/tiers\|refs/tiers.md" tests` plus `tests/skills/test_model_alias_policy.py`, run with the settings of the Constraints, with the result in `./artifacts/t1-tests.log`.
- `make verify-sync` passes after `make sync-dev`, so the ignored `.claude/` copy of `refs/tiers.md` equals the source.

## Phase 2: Make the cleanup-audit text and its guard agree

## Task 2: Extend the cleanup-audit guard test to reject the word Sonnet

In `tests/skills/test_model_alias_policy.py`, change `test_cleanup_audit_docs_match_the_audit_scanner_pin` (it asserts `audit-scanner` names `claude-gw-tier1b`, then lists the files under `src/superclaude/skills/sc-cleanup-audit-protocol` plus `src/superclaude/commands/cleanup-audit.md` that contain "Haiku") so that it also fails for any of those files that contains "Sonnet". Keep the function name and the `audit-scanner` assertion, update the docstring so it says the cleanup-audit docs name neither Haiku nor Sonnet because the audit agents' model is set in their agent files, and keep the failure message naming the files. Write the check so a failure names each offending file (a list of relative paths, as the test does today).

Acceptance criteria:
- Before Task 3 runs, `test_cleanup_audit_docs_match_the_audit_scanner_pin` fails and the failure lists exactly `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md` and `src/superclaude/commands/cleanup-audit.md`; the failing run is saved in `./artifacts/t2-red.log`.
- Every other test in `tests/skills/test_model_alias_policy.py` still passes in the same run (only that one test fails).
- `uv run ruff format --check tests/skills/test_model_alias_policy.py` and `make lint` pass.

## Task 3: Replace the word Sonnet in the eight cleanup-audit lines

Depends on: Task 2

Read each line, then change only the word that the move makes false and keep every other word. The eight lines are: `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` lines 68 ("`audit-scanner` (Sonnet), ... `audit-analyzer` (Sonnet), ... `audit-comparator` (Sonnet)"), 95 ("audit-scanner (Sonnet, Pass 1)" and the four others on that line) and 114 ("Uses Sonnet agents"); `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md` lines 77, 78 and 79 ("Sonnet agents" on each of the three pass lines); `src/superclaude/commands/cleanup-audit.md` lines 46 ("Pass 1 (Sonnet surface scan ...", "Pass 2 (Sonnet structural audit", "Pass 3 (Sonnet cross-cutting comparison") and 56 ("Uses Sonnet agents"). Use wording that stays true when the model changes, for example "the audit agents" or "(model set in the agent file)", the same way in all three files, and write no picker id and no model name. Run `make sync-dev` after the edits.

Acceptance criteria:
- `grep -rn "Sonnet" src/superclaude/skills/sc-cleanup-audit-protocol src/superclaude/commands/cleanup-audit.md` prints nothing, and `git diff` for the three files shows only the lines named above changed.
- `test_cleanup_audit_docs_match_the_audit_scanner_pin` and `test_tier_ids_appear_only_in_allowed_paths` in `tests/skills/test_model_alias_policy.py` pass.
- The tests that read the three files pass: those found with `grep -rln "sc-cleanup-audit-protocol\|cleanup-audit.md" tests` plus `tests/skills/test_model_alias_policy.py`, run with the settings of the Constraints, with the result in `./artifacts/t3-tests.log`.
- No sentence in the three files still contradicts the audit agents' model line: each edited line reads correctly on its own.
- `make verify-sync` passes after `make sync-dev`, so the ignored `.claude/` copies of the three files equal their sources.

## Phase 3: Correct the developer guide

## Task 4: Rewrite the `model:` paragraph of the developer guide

Edit the paragraph of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` that begins "The optional `model:` field is read by Claude Code as an alias" (line 414 at the time of writing; locate it by that text). It says `tests/skills/test_model_alias_policy.py` requires `opus`, `sonnet`, `haiku` or `inherit` except for the allow-listed issue workers. Read the test (`ALIASES`, `ISSUE_WORKER_PINS`, `OWNER_MODEL_PINS`, `test_frontmatter_model_is_an_alias_when_present`, `test_every_agent_has_an_explicit_model_outcome`, `test_plugin_agent_copies_carry_their_sources_model_line` and the rule that lets an ordinary agent name a known tier picker id) and the live agent files, then rewrite the first two sentences so they are true: the test requires an explicit `model:` outcome for every agent file; an agent file may name an alias, `inherit` or a known ccsession tier picker ID such as `claude-gw-tier1b` (the 12 agents named in `./source.md` do), the issue workers and judges and the two `opus` exceptions are allow-listed, and each plugin agent copy carries its source's model line. Keep the last two sentences of the paragraph unchanged ("The Agent call's `model` parameter accepts aliases only and overrides the frontmatter. So a skill that needs a pinned tier spawns the agent by `subagent_type` and must not pass `model`."). Do not touch line 485 or any other paragraph.

Acceptance criteria:
- The paragraph no longer says the test requires only `opus`, `sonnet`, `haiku` or `inherit` and names the picker-id case, the allow-lists and the plugin-copy parity test, each matching the test file as it is on disk.
- The last two sentences of the paragraph are byte-identical to the text before the edit, and `git diff` for `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` shows changes only inside that one paragraph.
- Tests that read the developer guide pass: those found with `grep -rln "Developer-Guide-Commands-Skills-Agents" tests`, run with the settings of the Constraints, with the result in `./artifacts/t4-tests.log` (if `grep` finds none, the log says so).

## Phase 4: Record the reflect decision

## Task 5: Write the owner-decision note about reflect's per-call models

Create `.dev/issues/916/reflect-per-call-model-note.md`. Read `src/superclaude/skills/sc-reflect-protocol/SKILL.md` around section 7.1 (reviewer composition, where `reflect-reviewer` is started with per-call model aliases) and section 11.3 (blind calibration, where a model class is picked for `confidence-calibrator`), and `.dev/issues/916/caller-override-inventory-tiers.md` (which already lists these callers if present on this branch). The note states, with the file and line number of each passage read from the live file: that a per-call model beats the agent file's `model:` line, so these two paths do not use `claude-gw-tier1b`; that this is a design choice of the reflect protocol (heterogeneous reviewer classes, disjoint calibrator class) and not stale text; that changing it would change reflect's behaviour and is therefore left unchanged here; and the one question for the owner (whether reflect should keep passing a per-call model for these two agents, or leave the choice to the agent file). It is written for the pull request description to quote. The reflect `SKILL.md` is not edited.

Acceptance criteria:
- `.dev/issues/916/reflect-per-call-model-note.md` exists, cites `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 and section 11.3 each with a line number that matches the live file, and ends with the single owner question.
- `git diff --stat` for `src/superclaude/skills/sc-reflect-protocol/SKILL.md` is empty and no file under `src/superclaude/agents/` or `plugins/superclaude/` changed in this plan.
