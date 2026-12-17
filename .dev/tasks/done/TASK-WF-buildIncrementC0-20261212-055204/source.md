Build increment C-0 READ HALF ONLY of the iteration ClickUp skill, exactly as section 18 of the design says, and nothing else. Design (governs): .dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md (sections 14, 16, 18 mainly; section 19 for the UNVERIFIED facts). Build: scripts/lib/clickup_api.py (Client, METHODS, ClickUpError, token_present, env_without_token, the read methods get_user, get_members, get_list, list_tasks, get_task, get_comments; the write-method rules and the one allow-list as the design states them, but NO live DELETE entry is built or sent by this increment), scripts/iterclick.py with the probe verb READ PART ONLY (probe --config <path> --out <fixture dir>), data/api-surface.json (reads the work report script already records marked verified with file and line evidence, everything else UNVERIFIED), tests test_clickup_api.py, test_request_parity.py, test_api_facts.py, the read part of test_live_smoke.py (opt-in, skipped by default), and scrubbed fixtures with made-up ids. All of it under src/superclaude/skills/sc-iteration-clickup-protocol/ with tests under tests/skills/iteration_clickup/. NO command file, NO SKILL.md, no registration edits. Do NOT build the write half (--scratch-list, scratch task, delete, probe --cleanup, probe journal, probe-results.md, probe-delete line, test_no_delete_no_time.py, write part of test_live_smoke.py), nor C-1, C-2, C-3, C-4. Plan step 1 must read the installer copy step (src/superclaude/cli/install_skills.py and whatever make sync-dev copies) to settle whether a skill folder with no SKILL.md is installed, follow the rule section 18 'Shipping C-0' states, and record what was found. Carry the notes of .dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md as notes, not blocking work. Hard limits: NO live ClickUp call and NO live GitHub write while building; every test runs on a fake transport and scrubbed fixtures with made-up ids; CLICKUP_API_TOKEN is never printed, written to a file, or put in a prompt or fixture; the live read probe is a documented, fixture-tested verb that is not run. Reuse the ClickUp facts of section 14 and do not re-derive them. Never type a branch name into any skill or test.

## Review findings of the first plan (regeneration section)

The first plan for this source was reviewed (reflect run pre-buildIncrementC0-20261212043649) and found to have 2 blocking and 10 medium defects. This plan is a regeneration. Facts established by that review that the new plan relies on: the ClickUp token variable is exported in the shell that builds this increment (checked without printing it); the installer's skill-folder test looks only at top-level files (install_skill.py lines 99 to 112); `.gitignore` line 13 (`lib/`) ignores `scripts/lib/`; `make lint` runs `lint-architecture` before ruff; lint-architecture Check 8 loops over `sc-*-protocol/SKILL.md` files that exist, so only Check 2 and `verify-sync` fail on a folder with no `SKILL.md`; the design, line 273, says the transport refuses a call that has no row in `data/api-surface.json`.

Blocking findings the new plan must fix:

- Task 6 acceptance ran `uv run python -I .../iterclick.py probe --help`; isolated mode leaves the script's own folder off `sys.path`, the task body never made `iterclick.py` add its folder, the no-token run named no `--out`, and no step created the config file it reads.
- With the token exported, the plan's no-token probe run, the live smoke test and the full-suite runs had no step that unsets the token and the live-test variables, so a quoted command could make live ClickUp reads against the build limit.

Medium findings the new plan must not repeat (defects of the first plan):

- The `create_task` evidence is a script outside the repository, but the evidence test accepted only repository, installed and fixture forms.
- The test required a row for every `Client` method against nine rows (`request` and `allow` are also methods).
- The transport's refusal of a call with no row was neither built nor listed as a deviation.
- `make lint` stops at `lint-architecture`, so ruff never ran on the new code and only `ruff format --check` was run.
- Nothing told the later pull request step that the `verify-sync` and `lint-architecture` failures are accepted; in CI `verify-sync` fails first and `lint-architecture` is then skipped.
- The plan said lint-architecture Checks 2 and 8 complain about the folder; only Check 2 does.
- The subtask fact over named subtask ids had no case for zero or one named id.
- A test in the API-facts task scanned probe output although the probe was built in a later task.
- Nothing re-ran the installer's skill list after the last task.
- The API-facts row check did not hold back a verb that uses an UNVERIFIED fact inside a verified row.
- The deviation list omitted the live-test variable names, the write methods, the refusal and the evidence form; bytecode caches would trip the folder scans; an empty fixtures folder passed its scan.

## Revision 1

- Replaces package: TASK-WF-buildIncrementC0-20261212-052411 (archived under .dev/tasks/archive/TASK-WF-buildIncrementC0-20261212-052411/)
- Review report: .dev/reflect/pre-buildIncrementC0-20261212052658/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
