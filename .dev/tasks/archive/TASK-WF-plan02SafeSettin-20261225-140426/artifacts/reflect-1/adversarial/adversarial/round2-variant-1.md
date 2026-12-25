## Rebuttal: Variant 1 (reviewer-1-card, sonnet)

### Response to criticisms

Short names used below. "Plan" is the task file. "Source" is `source.md`. A `.pyc` file is a compiled copy that Python keeps in a `__pycache__` folder. The "plain" copy is written by an ordinary Python import. The "pytest" copy (name contains `pytest-9.2.0`) is written by the test runner.

**I withdraw my Round 1 downgrade of the search check.** It rested on `grep` running `ugrep -I` (skip compiled files). The orchestrator ran `type grep` in the executor's shell and got `/usr/bin/grep`. The same command today prints five "binary file matches" lines and exits 0. The Round 2 grade is Blocking. The Variant 2 advocate was right.

**Which compiled files still hold the old name, and when.** The timing below is inferred from the code and was not run.

- **At the Task 2 check (plan line 88).** Nothing the plan runs before it does an ordinary import of the package. Task 1 runs only pytest, a one-file `grep` and `git diff`. Task 2 runs only pytest (plan lines 87 and 89). The subprocess calls I read in those test files run a bash hook (`tests/cli/test_install_hooks.py:1130-1169`) and `ccsession --help` (`tests/cli/test_update_command.py:217-226`), not the installer modules. So the plain `install_hooks.cpython-311.pyc` and `install_user_setup.cpython-311.pyc` still hold the name after a correct change. Pytest does not rewrite them, because it writes its own copies. If `grep` runs before any pytest run that follows the edit, the three pytest copies are stale too.
- **What the executor sees there.** At least two lines like `grep: src/superclaude/cli/__pycache__/install_hooks.cpython-311.pyc: binary file matches`, on standard error, with no source lines, and exit code 0 (which for `grep` means "found"). The criterion says "prints nothing". It is not met.
- **At the Task 6 check (plan line 169).** It will probably print nothing, by luck of order. Task 3 runs `make verify-sync` (plan line 103), and that does an ordinary import of `superclaude.cli.install_hooks` (`Makefile:361`). That import also loads `install_user_setup` (`cli/__init__.py:13`, `main.py:588`, `issue_watch/cli.py:31`, `issue_watch/launch.py:24`), so both plain copies are rewritten without the name. If Task 3 ran before Task 2 (both depend only on Task 1), and line 169 runs before the by-hand check (line 170), the two lines appear again. The source's own order runs the by-hand check first.

So the failure is expected at Task 2 and depends on order at Task 6.

**The Variant 2 advocate's other criticisms of my card.**

- "No source-to-plan sweep, so it missed the work order and the narrowed ban." Correct. I concede both.
- "No verdict line." Correct.
- "The list of stale documentation lines is incomplete." Correct, and both sides still missed most of it. See U-003.
- "A by-hand run would rewrite the stale files, but Task 2 searches earlier." Correct. `make verify-sync` rewrites them too, also after Task 2.

**One possible objection to my Blocking grade.** The same logic could seem to make the missing failed-save test Blocking, since adding it also changes an acceptance list. It does not. The search check is a named check (source line 148, plan line 169 "acceptance check 3") that gives the wrong answer for correct work. The missing test is coverage that no named check or source test list asks for. No existing check returns a wrong result without it.

**"The executor will see these are cache files and move on."** Possibly (inferred). That needs the executor to overrule a written criterion. The grade is about the text. The source having the same command (source line 148) and the fix being one flag do not lower it.

### Updated assessment

**Verdict: FAIL.** One Blocking finding (U-001, the same defect as X-002). Everything else is Medium, a Note, or not a finding.

| Point | Final position | Changed from Round 1 | One-line evidence |
|---|---|---|---|
| S-001 verdict | FAIL | Yes | U-001 is Blocking; one Blocking finding fails the review. |
| S-002 extra text outside the card format | Note | No | It changes no finding. |
| C-001 failed save of a linked hook script | Real gap, Medium | No | Plan line 158 gives safe behaviour; no planned test makes the save fail. |
| C-002 review method | Both directions are needed | No | Reading code found U-001 and U-002; reading source against plan found C-003 and line 175. |
| C-003 order of work | Real omission, Medium | No | Plan line 24 names issues 1773 and 1775 only; source lines 198-202 add three exclusions. |
| X-001 is the missing test blocking | No, Medium | No | The source's test list (lines 154-171) has no such test; no existing check gives a wrong result. |
| X-002 are the three acceptance checks sound | No. Check 3 fails on a correct change. Blocking | Yes | Real GNU `grep` reports the stale compiled files. |
| A-001 every source rule needs its own test | Rejected as a ground for Blocking; a ground for Medium where a user file can be overwritten | No | Source line 92 (live link without `--force` is skipped) also has no test in the list. |
| U-001 search check | Blocking (Decision) | Yes | The command of acceptance check 3 must change. Affects Task 2 and Task 6 (plan lines 88, 169). |
| U-002 false claim about the permission test | Medium | No | `install_hooks.py:195-198` fails before the backup; the test still passes. |
| U-003 list of documents left unedited | Medium, and far longer than either side said | Yes (was Note) | Plan line 30 names 2 lines; I found 16 more. |
| U-004 retention script and a dangling link | No behaviour gap. No finding. One path has no test | No | See below. |
| U-005 ordering rule dropped | Medium | No | The other specs carry it: `03-pinned-plugin-and-browser.md:94,110`, `10-remove-unused-code.md:73,89`, `11-one-copy-loop.md:81,103`. |
| U-006 the review's own requirement table | Not a plan finding (Note about the table), except source line 175 | No | The table is a review input, not part of the plan. |
| New: source line 175 ban | Real, Medium | No | Plan line 22 copies the first sentence of source line 175 and drops the second. |

**U-004 in detail.** `_backup_target` loops on `candidate.exists()` (`install_keep.py:36`). `exists()` follows links, so for a dangling link it says False. "While that name exists" therefore does not move past a dangling link: it picks that name. The next step, `touch(mode=0o600, exist_ok=False)`, then fails because the link occupies the name (inferred from POSIX behaviour; not run, and source line 214 says it was not checked). Task 3 deletes a file only "when the copy raises", so a failed `touch` deletes nothing. The error leaves `write_settings` before the temporary file is made, and `main` reports it (`retention.py:252-258`). That is what source line 41 requires. The only gap: `test_occupied_backup_name_is_reported` covers the hook step and the defaults step, not the retention script (plan line 53). Source line 161 does not ask for it. Adding it is optional.

**Line 175 in detail.** It is not a Safety case: no task runs `update` or `doctor` (plan line 170 calls Python functions directly). It is not a Missing case in substance: `install` is banned outright, and `update` and `doctor --fix` are banned against the real home (plan line 21). What the plan leaves open is a by-hand `update` or `doctor` against a temporary home, and a plain `doctor` anywhere. I did not check whether plain `doctor` writes anything.

### Agreed fixes

1. **U-001 / X-002 (Blocking).** At plan lines 88 and 169, replace the command with `grep -rnI "_backup_path" src/ tests/` and add: "`-I` skips compiled cache files; the source's command (source line 148) lacks it and reports stale `.pyc` files."

2. **C-001 / X-001 (Medium).** Add to Task 1 a test `test_linked_hook_script_whose_save_fails_is_not_written`: a live link whose file differs from the shipped one, `force=True`, and `shutil.copy2` made to raise `OSError` only when the destination name contains `.bak.`. Assert: result `False`, the script is named as failed, the link is still a link, the target's bytes and mode are unchanged, and another script is installed. Change the "sixteen" wording at plan lines 36 and 66 to include it, and name the test at plan line 168. The narrow trigger matters: `install_keep` and `install_hooks` use the same `shutil`, so a blanket failure would also fail the later copy and hide a swallowed error.

3. **C-003 / U-005 (Medium).** Add to Constraints: "This work goes first and does not run in parallel with deliverables 3 (pinned default plugin and browser install), 10 (remove unused code) or 11 (one copy loop), which share files (source lines 198-202)."

4. **New, source line 175 (Medium).** Add to plan line 22: "`superclaude install`, `update` and `doctor` are never run by hand on this machine, with any home folder."

5. **U-002 (Medium).** At plan line 84, replace "whose read-only folder now fails at the backup with a message that still contains "could not"" with: "which keeps passing but never reaches the backup: its read-only folder makes creating the `hooks` folder fail first (`install_hooks.py:195-198`)."

6. **U-003 (Medium).** At the end of plan line 30, list every unedited place, not two: `README.md:68`; `docs/getting-started/installation.md:746`; `docs/developer-guide/technical-architecture.md:114`; `docs/reference/troubleshooting.md:163`; `docs/user-guide/flags.md:358`; `docs/user-guide/how-we-work.md:3`; `src/superclaude/core/HOW-WE-WORK.md:3`; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:3`; `docs/onboarding/ironclaude-onboarding.html:510`; `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:368,1282,1335,1624,1667,1883,1884,1887,1890`. Do not edit them; Task 7 limits documentation edits to the upgrade guide.

### New evidence

- **The stale files are confirmed by content search.** `_backup_path` is present in `src/superclaude/cli/__pycache__/install_hooks.cpython-311.pyc`, `install_user_setup.cpython-311.pyc` and `install_hooks.cpython-311-pytest-9.2.0.pyc`. The other two files come from the orchestrator's run. In `src/` and `tests/` source text, my search found exactly the seven lines Task 2 removes or renames.
- **`make verify-sync` imports the package** (`Makefile:361`). Neither side had this. It is why Task 6 will probably pass while Task 2 does not.
- **The stale documentation set is 18 lines.** Two are on plan line 30 and 16 are missing (fix 6). Three of the missing ones are the routing guide (`HOW-WE-WORK.md` and its two copies). Nine are in one technical reference. Task 7 separately handles `upgrading.md:68,458`, and Task 6 handles `install_keep.py:8-9`. `CHANGELOG.md:409,516` are history entries and need nothing. Each listed line was matched by content search. I searched for the usual wordings, so a differently worded statement could still be missed.
- **The permission test claim is confirmed.** The fixture creates only `home/.claude` (`tests/cli/test_install_hooks.py:146-147`), the test makes it read-only (`:468-469`), and `install_hooks.py:195-198` returns "Could not create hooks dir", which satisfies the assertion at `:479`.
- **The failed-save behaviour is safe by construction.** The copy sits in a `try` that catches `OSError` (`install_hooks.py:292-297`), and `backup_if_differs` raises before it returns (`install_keep.py:50-52`).

Not checked: I ran no commands, tests or installer. The shell output about `grep` is the orchestrator's observation, not mine.
