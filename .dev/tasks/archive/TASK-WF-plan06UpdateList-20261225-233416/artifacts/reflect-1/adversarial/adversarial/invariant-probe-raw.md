# Invariant probe: Round 2 consensus on the plan for issue 1766, part 06

"plan" = TASK-WF-plan06UpdateList-20261225-233416.md. Read from the code and plan only; nothing was run.

## Findings

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: The C-002 repair (call the check with bad.md alone first) proves that an unreadable file by itself fails the skills check.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Neither call installs a skill (plan line 48), so `skills` is empty and `doctor.py:369-374` never runs. A build that returns passed True at `:369` before looking at unreadable files passes both calls, yet on a real install (skills present) doctor stays green with an unreadable file. Change to line 48: "Each case installs one skill with `_write_skill` (`:26-32`) before the first call."

ID: INV-002
CATEGORY: sufficiency_challenge
ASSUMPTION: The C-003 repair plus the C-002 assertions prove that plain `superclaude doctor` names the file whenever one cannot be read.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: The repair text asserts `warnings` only in the first call; the second call (unreadable file plus missing skill) keeps line 48's "details" assertions only. A build that adds `warnings` on the unreadable-only path and not on the missing-skill return (`doctor.py:362-367`) passes, and `main.py:541-548` then hides the file name without `--verbose`. Change to line 48: after "and calls the check again" add "and asserts the unreadable line is in `warnings` as well as `details`".

ID: INV-003
CATEGORY: collection_boundaries
ASSUMPTION: The missing skill of the readable command "shows that the other files are still checked" (plan line 48).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `doctor.py:353` loops over an unsorted `glob`, so the readable file may be visited before bad.md; a build that stops at the first unreadable file then passes, depending on the file system. No repair covers it. Change line 99: the loop reads `sorted(commands_dir.glob("*.md"))`; change line 48: the readable command's file name sorts after `bad.md` (for example `recommend`).

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: The C-005 wording (add the cross mark only when the message lacks it) closes the cross-mark gap.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: It changes plan line 66 only. The one new test (line 42) takes the raising path, where `main.py:24` supplies the mark, so a build that drops the mark at `main.py:510` still passes and returned failures (`install_skill.py:33,57`) print none. Change to line 42: "A first call, before the replacement, installs `no-such-skill` into the same folder and its failure line holds the mark once" (passes today, a guard). Rated Medium, not High: the mark is cosmetic.

ID: INV-005
CATEGORY: collection_boundaries
ASSUMPTION: "paths, sorted and joined with `, `" (plan line 99) is checked.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Every case of line 48 holds exactly one unreadable file, so a build that keeps only the last (or first) unreadable path passes. Optional change to line 48: put a second unreadable file in one call and assert both paths in the one line.

ID: INV-006
CATEGORY: sufficiency_challenge
ASSUMPTION: The C-001 filter (exclude the list test and the import-path test) makes Task 2's criterion passable.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Of the four new tests in the file, the update test is fixed by `main.py:394-433` with the exit rule at `:460-472`, and the install-skill test by `:503-510`; the list test needs `:114` (Task 3) and the import test `:12-13` (Task 5). The stub change lands in Task 1 (`test_update_command.py:168`). No existing test there was seen to depend on these edits. Whether the 32 existing tests pass today was not run; a pre-existing failure would defeat the filter and would show at this check.

ID: INV-007
CATEGORY: state_variables
ASSUMPTION: The set of red tests at each later task boundary stays outside that task's selection.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: After Task 2 the list and import tests are red; `-k "list"` (plan line 85) does not select the import test. After Task 3 only the import test is red; `-k "doctor or codegraph"` (line 105) does not select it. Task 5 runs everything (line 119).

ID: INV-008
CATEGORY: guard_conditions
ASSUMPTION: A `warnings` key added only for unreadable files keeps existing result-shape assertions and prints once.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `test_cli_doctor.py:43` and `:66-70` cover readable-only inputs, so both stay exact; `main.py:547` skips a detail already printed as a warning; an empty or absent commands folder reads no file (`doctor.py:352-354`).

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: The empty PATH in the list test (E-5a) does not break that test or the new-process import test.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `codegraph_list_lines` handles a missing program (`install_mcp.py:1059-1099`), as the existing test at `test_update_command.py:487-510` shows; `monkeypatch` restores PATH per test, and the import test starts `sys.executable` by full path.

ID: INV-010
CATEGORY: interaction_effects
ASSUMPTION: The E-3 repair (changelog committed on its own, last, after a fresh take-in) fits the rest of the plan.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Lines 22 and 27 speak of one commit ("The full test run happens once, before the commit"), while the repair makes two. Use the second advocate's wording for line 29 ("before each commit") and change line 27 to "before the first commit"; code taken in just before the changelog commit is then not retested, which the plan may state.

## Checked with no finding

- Counts: 32 collected tests today (counted from `test_update_command.py`), 9 `_run_step(` lines today in `main.py` and 18 after, six new tests (seven test cases), unchanged by the repairs.
- C-006: `_run_step` prints `step.__name__` (`main.py:24`), so a stand-in named `install_core_files` satisfies plan line 41.
- Import-path test: the other `sys.path.insert` under `src/superclaude/cli` (`review/decide/eval/freeze.py:115`) sits inside the `ENTRY_SOURCE` text (starts `:98`), not in imported code. Third-party imports were not checked; plan line 124 handles that case.
- `list_installed_commands`: the one other patcher is the stub at `test_update_command.py:160` (fixed by plan line 40); the other direct caller, `test_cli_install.py:548`, passes no argument.
- Not-UTF-8 and broken-link `bad.md` alone both crash today's loop (`doctor.py:353-354`), so the repaired test still fails first.
- Codegraph test: fails today at `doctor.py:203-211` and passes once `ValueError` is caught.
- HOME in the new tests: the update file's autouse fixture sets it (`:35-61`); the doctor tests pass explicit folders or `cg_home`.
