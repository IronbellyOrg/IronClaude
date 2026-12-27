## In plain words

Background: the hand-kept copy `plugins/superclaude/` had drifted from the sources in `src/`. This removes it (149 files), its build script, `VERSION`, the two Makefile targets, the packaging lines and the installer fallback.
What each answer does: merge: built packages no longer carry a plugins folder, and a test keeps it that way. Do not merge: the old copy stays.
Risks: a tool outside this repository that reads `plugins/superclaude/` or `VERSION` would break.

Refs IronbellyOrg/IronClaude#1786

## Who decided

The owner did not answer the retire question. A /sc:decide run picked it (run 20261227T091114Z-1671-1667-1786, question d3), relayed by the coordinator, who quoted the owner's chat words of 2026-12-27: "for my approvals coming up, run /sc:decide and decide for yourself". The plan was approved by a coordinator message carrying the plan hash. Nothing is merged until the coordinator has told the owner.

## Tests

No local full test run: the coordinator ruled it out and made the hosted checks the full gate (decision run 20261227T080304Z-hosted-gate-1789-1854). Run locally: the changed test files, `tests/core`, `tests/docs`, `tests/commands` and `tests/cli/test_verify_sync_hooks.py` (12510 passed, 15 skipped, 2 expected failures), then lint and `make verify-sync`.

## Files changed outside the issue's allowed list

- `README.md`, `CLAUDE.md`, developer, reference and user documents, the README files under `src/superclaude/` and `scripts/`: they described the copy.
- `.secrets.baseline`: held an entry for a deleted file.
- `tests/docs/test_post_release_docs.py`, `tests/docs/test_watcher_docs_wording.py`, `tests/skills/test_issue_precedent.py`, `tests/recommend/fixtures/routing_refresh_cases.json`: they depended on text or test names this change removed.
- `docs/testing/release/README.md` and the release-test catalogue: named the deleted baseline or the plugin folder.
- `tests/cli/test_coordinator_standing_branch.py`, `tests/cli/test_issue_body_templates.py`, `tests/commands/test_impact_command.py`, `tests/hooks/test_auggie_flag_clear_mcp_prefix.py`, `tests/identity/test_roles_file.py`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_confirmation_channels.py`, `tests/skills/test_mcp_proxy_names.py`, `tests/skills/test_release_testing_build_template.py`, `tests/skills/test_review_old_rule_scan.py`, `tests/skills/test_worker_contract.py`, and any other changed test not on the list: they read or compared the removed copy.
- `.dev/tasks/`: the task records of this run and two archived earlier plan drafts, which this repository always commits.
- The diff is over the 400-line cap, which comes with removing the copy.

## Remaining `git grep -n 'plugins/superclaude'` hits

- `CLAUDE.md` line 84: inside a checksum-pinned rule that needs the owner's yes to edit.
- `CHANGELOG.md`, `docs/designs/`, `docs/architecture/`, `docs/memory/`, `docs/testing/` (release records) and `docs/reference/pm-agent-autonomous-reflection.md`: dated history.
- `docs/generated/`: generated contributor pages that are now out of date (they still name the removed build targets); the plan leaves them unchanged.
- `docs/developer-guide/agent-dispositions.md`: audit snapshot; the page says the copy was removed.
- `tests/`: a guard that a retired file stays absent, made-up paths in fixtures, and recorded data (captured issue bodies, task lists, review specs, edit inventories).

## Known notes (left open)

- The root `.claude-plugin/plugin.json` and the root `agents/` and `commands/` folders (whose README files named the plugin copy) were removed on the development branch by other work; nothing is left to do for them.
- Pull request 1978 (one shared keep-or-replace step in the installers) has merged; no clash with this change remains.
- This pull request is opened only through `/sc:pr-submit --monitor 3`, against IronbellyOrg/IronClaude, base branch integration.
- `src/superclaude/scripts/clean_command_names.py` stays; the audit suggested retiring both copies together.
- `scripts/release_prep.py` line 113 still lists `plugins/`.
- `docs/developer-guide/sweep-engine.md`, a past work-plan row, mentions the plugin copy.
- The plan review ran with read-only reviewers only, without the calibration and debate steps.

Reference searches made before each removal are in `artifacts/t5-refs.md`, `t6-refs.md`, `t7-refs.md` and `t6-wheel.md` of the task package under `.dev/tasks/`.

## Findings of the issue: one outcome each

- Removed with the plugin copy, its build or `VERSION`: C-0011, C-0015 to C-0102, C-0179 to C-0195, C-1023, C-1113 to C-1119, C-1122, C-1132, C-1145, C-1161, C-1361 to C-1374, C-1377 to C-1382, C-1384, C-1385, C-1387 to C-1393, C-1396 to C-1401.
- C-1018, known note: `VERSION` is gone; the other version numbers still differ.
- C-1034, known note: the plugin leftovers are gone; other upstream leftovers were not reviewed.
- C-1120, C-1121, C-1360, known note: the plugin copy of the script is removed; the source copy keeps the fault.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
