# Outcomes of the 53 audit statements (issue 1788)

## Before the table

- Private vulnerability reporting: the coordinator reported it switched on (msg_09c1d00fda35). This session changed no repository setting.
- Changed outside the allowed-files table: `.github/workflows/contract3-generator-constraint-lint.yml` (permissions block), `src/superclaude/execution/__init__.py` (usage example named the removed context key), `tests/ci_support/test_root_build_guards.py`, `tests/unit/test_reflection_context.py`, `tests/docs/test_root_audit_contracts.py` (new tests), `.dev/tasks/archive/TASK-RF-reflect-reviewer-guard-20260622-200400/` (archived task file).
- Removed or moved, with the reference search: `package.json`, `return-contract.yaml`, `superclaude`, `POST-REFLECT-TASK.md` (`t2-references.md`); `PROJECT_INDEX.md`, `PROJECT_INDEX.json` (`t3-references.md`).
- The `repo-index` agent text hash was refreshed for issue 769. Authority: owner chat, 2026-12-27, "for my approvals coming up, run /sc:decide and decide for yourself", decision D3-a relayed by the coordinator.
- Changed lines excluding deleted files: 1152 in edited files plus 287 in new test files, under the 1,500 limit.

Count check: the numbers under `## Findings` of the issue body (`jq -r .body .dev/issues/1788/issue.json`, then `grep -o` for `C-` and four digits, `sort -u`) give 53; `grep -c` for table rows starting `| C-` in this file gives 53, all different.

## Table

| Statement | Grade | Outcome | Commit | Test or reason |
|---|---|---|---|---|
| C-1127 | high | fixed: task file archived | commit: pending | tests/docs/test_root_audit_contracts.py |
| C-1100 | low | fixed: archived | commit: pending | |
| C-0196 | look | fixed: archived | commit: pending | |
| C-1128 | high | fixed: policy rewritten | commit: pending | tests/docs/test_security_policy_current.py |
| C-1098 | medium | fixed | commit: pending | tests/docs/test_security_policy_current.py |
| C-1103 | low | fixed: download-source line gone | commit: pending | |
| C-1104 | low | fixed: dead links gone | commit: pending | |
| C-1105 | low | fixed: stale version and command gone | commit: pending | |
| C-1129 | high | fixed: package.json removed | commit: pending | tests/docs/test_root_audit_contracts.py |
| C-1019 | low | fixed: removed | commit: pending | |
| C-0199 | look | fixed: removed | commit: pending | |
| C-1125 | delete | fixed: return-contract.yaml removed | commit: pending | |
| C-1133 | delete | fixed: removed | commit: pending | |
| C-1021 | low | fixed: removed | commit: pending | |
| C-0201 | look | fixed: removed | commit: pending | |
| C-1126 | delete | fixed: wrapper removed | commit: pending | |
| C-0205 | look | fixed: removed | commit: pending | |
| C-1003 | medium | fixed: actions pinned, permissions set | commit: pending | tests/ci_support/test_workflow_action_pins.py |
| C-1004 | medium | fixed: comment corrected | commit: pending | tests/ci_support/test_workflow_action_pins.py |
| C-1033 | medium | known note | | Plugin, fixtures, test-plugin, verify, Check 8 and the secrets hook are fixed with tests; the `EXIT=` line was deleted and has no test. `scripts/cleanup.sh`, also named, is unchanged: it is outside this area's files. |
| C-1035 | medium | known note | | Actions are pinned. `uv.lock` stays untracked and dependencies keep lower bounds only: locking changes how CI installs. |
| C-1008 | low | fixed | commit: pending | |
| C-1009 | low | fixed | commit: pending | |
| C-1010 | low | fixed | commit: pending | |
| C-1005 | medium | fixed | commit: pending | tests/test_precommit_secrets_hook.py |
| C-1139 | reference | fixed: entry labelled historical | commit: pending | |
| C-1140 | reference | fixed: entry labelled historical | commit: pending | |
| C-1141 | reference | fixed: entry labelled historical | commit: pending | |
| C-1142 | reference | fixed: entry labelled historical | commit: pending | |
| C-1532 | reference | fixed: entry labelled historical | commit: pending | |
| C-1136 | note | fixed: four entries labelled | commit: pending | |
| C-1138 | reference | fixed | commit: pending | |
| C-1102 | low | fixed | commit: pending | |
| C-1011 | low | fixed: build/, lib/, lib64/ anchored; logs/ stays unanchored because nested log folders are run output | commit: pending | |
| C-1099 | low | fixed | commit: pending | |
| C-1137 | note | fixed | commit: pending | |
| C-1012 | low | fixed | commit: pending | |
| C-1013 | low | fixed: target removed | commit: pending | |
| C-1014 | low | fixed: the message now says to delete leftover mirror files by hand | commit: pending | |
| C-1015 | low | fixed | commit: pending | |
| C-1016 | low | fixed | commit: pending | |
| C-1017 | low | fixed | commit: pending | |
| C-1030 | nit | fixed | commit: pending | |
| C-1134 | note | fixed: target removed | commit: pending | |
| C-1130 | low | fixed: PROJECT_INDEX.json removed | commit: pending | |
| C-0197 | look | fixed: removed | commit: pending | |
| C-1101 | low | fixed: PROJECT_INDEX.md removed | commit: pending | |
| C-1131 | low | fixed: removed | commit: pending | |
| C-0198 | look | fixed: removed | commit: pending | |
| C-1020 | low | fixed: jinja2 dropped | commit: pending | |
| C-1123 | low | known note | | `pyproject.toml` (6.5.0), `.claude-plugin/plugin.json` (4.3.0), `VERSION` (3.7) and `src/superclaude/__version__.py` still differ; only the `package.json` copy is gone. `VERSION` is excluded from this area. |
| C-1135 | note | known note | | The package links are fixed. The lines that ship `plugins/` belong to the plugin work area. |
| C-1029 | nit | fixed | commit: pending | |

## Submission (after this task)

One commit, `pending` replaced by its hash in the pull request body, `/sc:pr-submit --monitor 3`, a URL under `https://github.com/IronbellyOrg/IronClaude/pull/`, and issue 1788 named with `Refs`.
