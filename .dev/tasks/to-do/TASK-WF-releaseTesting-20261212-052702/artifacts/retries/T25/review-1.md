# t25 review: coverage test, catalogue changes, G01 entries

Reviewer: independent. Worktree: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill (branch clayphi/issue-1267-steps).
Read-only: nothing in the worktree was edited, staged or committed. All mutations ran on copies in /tmp/rt-t25rev.5WmvrrA2 (kept, not deleted).

## Verdict: PASS

No Blocking finding. Two Medium and four Note findings below.

## What was checked and the result

### Tests run (all pass on the unmutated worktree)
- tests/skills/test_release_testing_coverage.py: 28 passed
- test_release_testing_templates.py 9, test_release_testing_file_tests.py 221, test_release_testing_protocol.py 41, test_release_testing_record.py 414, test_release_testing_promote.py 95, test_release_testing_e2e_install.py 47, test_release_testing_baselines.py 29, tests/commands/test_release_testing_command.py plus tests/cli/test_cli_registration.py 25: all passed.
- `ruff check` and `ruff format --check` on the test file: clean.
- Test file and the added diff lines: no em or en dash, no non-ASCII at all, no hardcoded absolute path (the root comes from `Path(__file__).parents[2]`).

### (1) Shipped names come from the installer functions
- `shipped_names()` calls `list_available_commands()`, `list_available_agents()`, `list_available_skills()`, `_FRESHNESS_SCRIPTS`, `_LEGACY_SCRIPTS` and `main.commands`, plus a directory listing of `skills/ccsession-tag/hooks/`. Nothing is hardcoded, except a sanity floor `len(shipped) >= 150`.
- Independent count (a separate script with `uv run python -I`: file listing for commands, agents and skills, `ast` for the two hook lists, `main.commands`, directory listing for ccsession): cmd 39 (40 files minus README.md), agent 45, skill 31, hook 23, cli 19 = 157. The catalogue `covers` cells hold 157 names, all unique, none extra, none missing. Matches the test.
- The `ccsession-` mapping: the two files are `session-start.sh` and `session-name.sh`; the test emits `hook:ccsession-session-start.sh` and `hook:ccsession-session-name.sh`, the names the committed catalogue (Task 4) and `G17-session-ccsession.md` already use. The prefix is a naming convention that comes from the catalogue, not from an installer function; the test and the catalogue agree. Fine.
- New-surface mutations on a copy of `src/superclaude` (copy of the tree with the test file copied beside it, `PYTHONPATH` pointing at the copy): a fake command file, a fake agent file, a fake skill directory, a third ccsession hook file, an extra entry in `_LEGACY_SCRIPTS`, and an extra click command on `main`. Each made `test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists` fail with, for example, `cmd:zz-fake is shipped (list_available_commands()) but is in no 'covers' cell: add it to templates/catalogue.md and its step file`. After reverting, it passed again. So the test does see new surfaces of every kind.

### (2) Mutation matrix (copies; driver called the test file's own check functions on the copy)
Unmutated copy: no check fails. Then:

| Mutation | Result |
|---|---|
| drop `cmd:help` from G01 covers | FAIL: coverage names `cmd:help` with the fix text; heading check also names it |
| drop `#### cmd: help` heading | FAIL: names `cmd:help (row G01)`, the file, and the fix text |
| add G09 to the safety set | FAIL: names `added ['G09']` |
| remove A3 from the safety set (flag flipped) | FAIL: `removed ['A3']` |
| delete row A3 | FAIL: `removed ['A3']` |
| duplicate row G09 | FAIL: `the row id G09 appears 2 times` (and coverage names the doubled names) |
| `claude -p 'x'` in a Do block of G09 | FAIL: file and line named |
| `claude  -p`, `claude --print` in pipelines or env prefixes | FAIL: both lines named |
| `claude --print` in prose before the steps | FAIL: line 9 named |
| a `tests/skills/test_gone.py::test_x` path in a step file | FAIL: file, line and path named |
| delete the G13 step file | FAIL: row and file named |
| G04 complexity set back to Simple, or to an invalid value | FAIL: row G04 named |

All mutations fail with the surface named; none passes silently, except the limit in finding N1.

### (3) The three complexity changes
D4.5 (design line 152) says: Simple for C1, A6, P1 and for a group whose step file has no Tier B step; Medium for B1, U1 to U3, A1 to A5, R1 and a group with Tier B steps (it is "a guess to be set when the step files are written"). The plan (Task 4) says only "`complexity` follows the proposal of D4.5". Both agree; the implementer used D4.5 and so do I.
I counted `####` steps under each `### Tier B` heading in the real step files (an independent script that skips fenced blocks): G04 has 2 Tier B steps, G06 has 0, G10 has 0. So G04 Simple to Medium, G06 Medium to Simple and G10 Medium to Simple are right. The unchanged groups agree too (G05, G11, G13, G14 have 0 Tier B steps and are Simple; all others have one or more and are Medium).
Changing a Task 4 file here is acceptable: Task 4 wrote the values before any step file existed, and D4.5 says to set them when the step files are written; Task 25 depends on Tasks 20 to 22 for that reason. Without the change the new complexity assertion fails.
Readers of the column: `scripts/file-tests.sh` reads it and validates only that it is Simple, Medium or Complex (`rows` passes it to the settings helper); `test_release_testing_file_tests.py` and `test_release_testing_record.py` and the command test mention the word. All of them pass with the new values.

### (4) G01 `cmd: release-testing` entry
- The entry types `/sc:release-testing --commit not-a-hex-value` into a live session in a scratch repo `$S` (git init, one file, no `origin`, no `.github/branch-roles.conf`).
- Command file: `## STOP rules (checked before Activation)` comes before `## Activation` (a test pins that order) and lists "a `--commit` that is not 7 to 40 hex digits" as "print the usage block and stop, with no write". So the claim is true by the command's text: a non-hex value stops before the skill is invoked and before any read or write of GitHub or git.
- It is an instruction to the model, not code, so I also checked what would happen if the model skipped it and loaded the skill. `SKILL.md` Wave 0 reads `.github/branch-roles.conf` first; the scratch repo has none, so it stops with `E-NO-ROLE` before `gh auth status` or any `gh` call, and "a STOP does nothing else". Even past that, `file-tests.sh` and `promote.sh` reject a non-hex `--commit` with a usage error (`^[0-9a-fA-F]{7,40}$`), and there is no `origin` for `<R>`. There is no path to a write outside the scratch area. Not Blocking.
- Format: three blocks (Do, Expected result, Result), kind `cmd`, correct placement under Tier C, followed by the git status check; a pytest paragraph names `tests/commands/test_release_testing_command.py`, which exists. No branch name, no `src/superclaude` path in the step, no non-ASCII.
- Skill entry `#### skill: sc-release-testing-protocol` (Tier A): I ran its Do commands against the source tree: `exit=0`, `1`, `1`, `files done` with no `missing` line, as the Expected result says. It only reads files. The files it lists match the skill folder exactly.

### (5) Row count and flakiness
- The 47 is not hardcoded. `row_counts()` counts groups and cross-cutting rows from the catalogue and the groups whose step file has a Tier C step (16 today: G16 and G18 have none; 13 + 18 + 16 = 47) and asserts `<= 49`. Only `(18, 13)` is pinned, which the plan and design fix.
- All inputs are files in the repo, so the test is deterministic when later tasks change step files; it fails only when a step file breaks a rule (as intended). It uses `git ls-files` for the `paths` check and skips if git is missing.
- The glob matcher mirrors `record.sh` (`$f == $g || $f == $g/*`, `*` crosses `/`).

## Findings

### Medium
M1. G01 `cmd: release-testing` Expected result says "no skill is loaded". The installed core CLAUDE.md (src/superclaude/core/CLAUDE.md, line 90) tells the live session to invoke a `/sc:` command's skill "before any other output", so in a session of the installed candidate the skill may load before the STOP rules are applied. The command still prints only the usage (and, per the Wave 0 analysis above, cannot act outside the scratch area), but the runner would record FAIL for a skill load that the safety rule makes likely. G10 `cmd: cli-eval` already accepts "skill loaded, then the usage block". Suggest relaxing to: usage block printed, nothing filed, no question about assignees, no `gh` call, `git status` empty; a skill load before the usage block is tolerated. Not Blocking: the entry cannot act outside the scratch area either way.

M2. `coverage_problems` text for the two lesser cases ("not shipped" and "in two rows") does not contain the exact phrase "add it to `templates/catalogue.md` and its step file" (they say "fix the name in ..." and "keep it in one row"). The plan asks that failure text carry that phrase; it does for both required cases (removal of a name, removal of a heading). Low impact; align the wording if cheap.

### Note
N1. `headless_problems` keeps the last `####` heading as sticky across later `###` and `##` headings. G03 and G09 each end with a `[NOT RUN: 16 Nov ruling]` step, so a `claude -p` appended after that last step (including under a new `## Notes` heading) is not caught. My first prose mutation appended there and passed for this reason; the same text before the steps fails. Reset `heading` at any `#`-level heading to close it.
N2. `test_the_catalogue_expands_to_the_expected_row_count` recomputes the same sum that `row_counts()` returns, so the equality half cannot fail on its own; the real guards are `(18, 13)` and `<= 49`. It does not compare against what `file-tests.sh rows` expands. Optional strengthening only.
N3. `ABSENT_ON_PURPOSE = {"tests/sc-task/"}` and the `>= 150` floor are small hardcoded values; both are commented or obvious. `tracked_files()` also lists files deleted in the working tree but still in the index (`--cached`), which could let a `paths` glob match a deleted file; negligible.
N4. The `ccsession-` prefix is a convention taken from the catalogue (Task 4), not from an installer function; if the catalogue is ever renamed, test and catalogue must change together (they do today).

## Items not checked
- I did not run a live Claude session, so M1 (whether the skill really loads before the STOP rules) rests on reading the command file, the core rule and SKILL.md, not on observation.
- I did not run `make verify-sync` or the full test suite (the 9 release-testing test files and the CLI roster test were run).
