# Part 11 of issue 1766: one shared copy step in the installers instead of five copies

## Coordinator order (2026-12-27)

"check the part is still real in today's code (count the copies; if they are no longer five or the shared step is not worth it, stop and say so), write the plan with /sc:workflow, and send me the approval ask with its hash. Build nothing before my approval. No change in behaviour; a failing-first test where behaviour could change."

## Checked against today's code (branch ironbelly/issue-1766-p11 at db543cc7de)

The part is still real: the step "keep the user's file, or save a copy of it and replace it" is written out five times, all under `src/superclaude/cli/`:

| File | Function | Differences to keep |
|---|---|---|
| `install_core.py` | `install_core_files` (about lines 75-95) | replacement errors caught as `Exception` |
| `install_commands.py` | `install_commands` (about lines 59-82) | a kept differing file is recorded inside the skip branch; `Exception` |
| `install_agents.py` | `install_agents` (about lines 54-74) | `Exception` |
| `install_templates.py` | `install_templates` (about lines 74-93) | makes the parent folder before the replacement; `Exception` |
| `install_user_setup.py` | `_copy_tree` (lines 112-132; used by rules and output styles) | makes the parent folder; replacement errors caught as `OSError` only; failure text names the full target path; counts instead of names |

All five share: an existing file is kept without force; with force a differing file is saved by `backup_if_differs`; a failed save records "could not save a copy first, left untouched (<error>)" and leaves the file; a saved copy is reported even when the replacement then fails.

Worth it: yes, but modest. One rule about overwriting would otherwise need five edits, and the copies have drifted once already.

## What to build

- One function in `src/superclaude/cli/install_keep.py` holding the one-file step: skip when the target exists and force is off (nothing touched, caller records the skip); otherwise save a differing file and add its path to the caller's list BEFORE replacing; a failed save raises a small exception type of the helper (not an `OSError`), carrying the same words as today; the replacement uses `shutil.copy2` and its errors are not caught in the helper, so each caller keeps its own `except` clause and message.
- Each installer keeps its own loop, names, counts, messages, kept-differing notes and parent-folder creation.
- Fewer lines of source than before (`git diff --stat` over `src/`).

## Tests

No behaviour change is intended, so there is no test that fails today. Guard tests are added first, seen to pass on today's code, and must still pass after the change:

- a `commands` row in the shared table of `tests/cli/test_install_keep.py` (its report lines name a command as `/<stem>`, its failure lines as `<stem>`);
- for the rules installer (`_copy_tree`), a test that a saved copy is still reported when the replacement then fails.

Each guard is shown able to fail: after the change, temporarily remove the "add the saved path before replacing" line, see the guard fail, and restore it (the output is saved as evidence).

Every test uses a temporary HOME. Never run `superclaude install`, `update` or `doctor` against the real home; nothing is installed on this machine.

## Not part of this

- The merge of file-writing helpers (issue 1773). `_write_settings`, `_private_copy`, the hook script installer and the skill folder installers are not touched.
- The plugin-copy fallback in `install_commands.py` (issue 1786, open).
- Templates and examples content (issue 1785, open).

## Changelog and closing

`CHANGELOG.md` gets one short entry under Unreleased as the last change. `make verify-sync`, `make lint` and `make test` pass before the commit; the full test run waits for the coordinator's word. No commit or push before the coordinator's word. The pull request says "Refs IronbellyOrg/IronClaude#1766 (part 11)", no closing word.

## Revision 1

- Replaces package: TASK-WF-part11PlanSource-20261227-051320 (archived under .dev/tasks/archive/TASK-WF-part11PlanSource-20261227-051320/)
- Review report: .dev/tasks/archive/TASK-WF-part11PlanSource-20261227-051320/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part11PlanSource-20261227-053045 (archived under .dev/tasks/archive/TASK-WF-part11PlanSource-20261227-053045/)
- Review report: .dev/tasks/archive/TASK-WF-part11PlanSource-20261227-053045/artifacts/re-review-2b.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-part11PlanSource-20261227-053431 (archived under .dev/tasks/archive/TASK-WF-part11PlanSource-20261227-053431/)
- Review report: .dev/tasks/archive/TASK-WF-part11PlanSource-20261227-053431/artifacts/coordinator-finding.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
