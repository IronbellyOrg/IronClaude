# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe)
- Convergence achieved: 100% of diff points (8 of 8), status CONVERGED (no HIGH unaddressed item)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session)
- Note: a follow-up message to the Round 1 advocates was not possible (the launch-level guard blocks it), so Round 2 used a fresh advocate session per side that read the Round 1 files.
- Orchestrator observation given to both Round 2 advocates (run output, 2026-12-25): `type grep` prints `grep is /usr/bin/grep`; `grep -rn "_backup_path" src/ tests/` prints seven source lines on standard output and five `grep: <file>.pyc: binary file matches` lines on standard error, exit code 0. After Round 2 the judge also ran `grep -rnI "_backup_path" src/ tests/`: the same seven source lines and no line for a compiled file.

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer-1-card, sonnet)

#### Advocate: Variant 1 (reviewer-1-card, sonnet)

##### Position Summary

Variant 1 checked the plan against the code. It found defects that a match between the plan and the source cannot show: a check command that can give a false failure, a false claim about an existing test, and an incomplete list of stale documentation lines.

I withdraw the blocking grade on my own main finding (the grep check). Under the grading rule I now see no blocking finding in either card. My position is a pass with notes, with these Medium items to fix in the plan:

1. Add a test for a linked hook script whose saved copy fails (Variant 2 has the better version of this).
2. Add the source's ordering rule against deliverables 3, 10 and 11 (Variant 2 only).
3. Add `-I` or `--exclude-dir=__pycache__` to the grep check (Variant 1 only).
4. Correct the claim about `test_case_6_permission_denied` (Variant 1 only).
5. State the full ban on running `update` and `doctor` by hand on this machine (inside Variant 2's third finding).

Not checked: I ran no commands, tests or installer. All runtime statements below come from reading code and files.

##### Steelman: Variant 2

The strongest case for Variant 2 is this.

- A plan is a handoff. Every restriction and every failure rule in the source must survive into it, because the person who executes may read only the plan.
- The source says: "A mistake here touches the user's settings, so the failure paths are tested" (source line 8). Neither card cited this line. It helps Variant 2.
- Source line 94 says a linked hook script that cannot be saved first is not written. No planned test makes that save fail. A later change could swallow the error, overwrite the user's own file, and every acceptance check would still pass. That path destroys user content.
- The fix adds a check to the acceptance list. Read literally, that "changes an acceptance check", which is the Decision ground for blocking.
- The source says of deliverables 3, 10 and 11: "It may not run in parallel with these, because they share files, and this work goes first" (source lines 198-202). The plan names issues 1773 and 1775 only (plan line 24). It refers to deliverable 1 (plan lines 27 and 30) and drops these three.
- A coverage table with 66 rows can look complete while it omits clauses. Checking outside the table is the right habit.

##### Key Strengths Claimed

**1. The grep check has a real flaw (U-001).**
- Plan lines 88 and 169 require `grep -rn "_backup_path" src/ tests/` to print nothing.
- I checked again: `src/superclaude/cli/__pycache__/install_hooks.cpython-311.pyc` and `install_user_setup.cpython-311.pyc` each contain that text today.
- Real GNU grep reports a match in a binary file (inferred from grep's documented behaviour, not run).
- Variant 2 says it matched all three checks to tasks. Matching a check to a task does not test whether the check can pass.

**2. The claim about an existing test is false (U-002).**
- Plan line 84 says the read-only folder in `test_case_6_permission_denied` "now fails at the backup".
- The fixture creates only `home/.claude` (`tests/cli/test_install_hooks.py:143-148`). The test makes that folder read-only (`:469`).
- The hooks folder does not exist, so `hooks_dir.mkdir` fails first and returns "Could not create hooks dir" (`src/superclaude/cli/install_hooks.py:195-198`).
- The test passes, because the message contains "could not". It never reaches the changed code.

**3. The documentation list is incomplete (U-003).**
- I confirmed both places: `docs/getting-started/installation.md:746` and `docs/developer-guide/technical-architecture.md:114` say hook scripts get no copy.

##### Weaknesses in Variant 2

**Variant 2's first finding, the ordering rule (blocking, Missing).** The omission is real. The blocking grade is not.
- The rule binds whoever schedules deliverables 3, 10 and 11. It changes nothing that the executor of this plan builds, tests or delivers.
- Running this plan now already satisfies "this work goes first" (inferred: I did not check whether deliverables 3, 10 or 11 have started).
- The plan names the source file beside it (plan line 14 and the `source:` header), so the rule is not lost.
- Grade: Medium. Add one sentence to the Constraints section.

**Variant 2's second finding, the failed save of a linked hook (blocking, Decision).** The gap is real. The blocking grade is not.
- The required behaviour is in the plan: "When it raises `OSError`, the existing `except` puts the script in the failed list and nothing is written" (plan line 158). Following the text gives safe code.
- The code shape supports this. The copy sits inside one `try` (`install_hooks.py:292-297`), and `backup_if_differs` raises before it returns (`install_keep.py:42-52`). A save placed first inside that `try` skips the overwrite by construction.
- The source's test table (source lines 154-171) has sixteen tests and none for this case. The plan follows that table exactly.
- Variant 2 labels this Drift (a departure from the source). The plan does not depart from the source here. It shares the source's gap.
- "Any added test changes an acceptance check" would make every missing test blocking. The rule needs a check "that the deliverable rests on".
- Grade: Medium.

**Variant 2's third finding, the coverage table (Medium).** This is a fault in the review's own input, `artifacts/reflect-1/artifacts/inferred-requirements.md`. It is not a fault in the plan. Variant 2 says so itself: the absence "is not itself evidence of missing implementation work". One item inside it is a real plan point, see Concessions.

##### Concessions

**My blocking grade on the grep check is wrong for the usual executor.**
- In Claude Code's Bash tool, `grep` is replaced by a shell function that runs `ugrep` with `-I` (skip binary files) and `--ignore-files` (obey `.gitignore`). See `/home/coder/.claude/shell-snapshots/snapshot-bash-1792884625768-71gnht.sh:101-116`. `.gitignore:2-3` excludes `__pycache__/` and `*.pyc`.
- So an agent that runs this check there gets no output on a correct change.
- The false failure needs real GNU grep: a plain terminal or a script file. My card did not say this.
- Python also rewrites a stale `.pyc` on the next plain import, and the by-hand check imports both modules (inferred, not run).
- Grade: Medium, not blocking. The fix is still worth one word, `-I`. The source states the same command (source line 148), so the plan copied the flaw faithfully.

**My other concessions:**
- I graded the failed-save test MINOR. Under the grading rule it is Medium. Variant 2 gives a better test: target bytes unchanged, mode unchanged, link kept, script reported as failed, another script installed. Use that one.
- I missed the ordering rule.
- I missed a narrowing that Variant 2 lists inside its third finding. Source line 175 says `install`, `update` and `doctor` are never run by hand on this machine. Plan line 21 bans `superclaude install` on this machine, but bans `update` and `doctor --fix` only against the real home. No plan task runs either command, so this is Medium, not blocking. It deserves its own line.
- My documentation list is also incomplete. `README.md:68` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1667` state the same "no copy" rule.
- My card has no verdict line and no deviation class per finding. Variant 2 is clearer on both.

##### Position per difference point

| Point | My position | One-line evidence |
|---|---|---|
| S-001 (verdict line) | Variant 2 is better on form. Its FAIL result is wrong. The form changes no grade. | My card has no verdict line. Both of Variant 2's blocking items are Medium under the rule. |
| S-002 (extra off-format text) | Note. Both cards have it. | My card's opening note and table, and Variant 2's table, change no finding. |
| C-001 (failed save of a linked hook) | Real gap. Medium. Use Variant 2's test. | Plan line 158 states the behaviour. No planned test makes the save fail. |
| C-002 (review method) | The methods complement each other. Code checking found defects that table matching cannot. Source matching found the ordering rule I missed. | Plan line 84 is disproved only by reading `install_hooks.py:195-198`. |
| C-003 (order of work) | Real omission. Medium. | Source lines 198-202 against plan line 24. |
| X-001 (is the missing test blocking) | Not blocking. Medium. | The source's test list (lines 154-171) has no such test, and the plan's text already gives safe code. |
| X-002 (are the checks sound) | Variant 1 is right that the grep check is fragile. It passes in Claude Code's shell and can fail under real GNU grep. Medium. | Both plain `.pyc` files contain `_backup_path`. The shell snapshot shows `grep` runs with `-I`. |
| A-001 (each source rule needs its own test) | Reject as a ground for blocking. Accept as a ground for Medium on a path that can overwrite a user file. | Source line 92 (a live link without `--force` is skipped) also has no test, and neither card asked for one. |
| U-001 (grep check) | Real. Medium (lowered from blocking). | See X-002. |
| U-002 (`test_case_6` claim) | Real. Medium: the statement is false, but nothing rests on it and the test still passes. | `test_install_hooks.py:143-148` and `:469`, then `install_hooks.py:195-198`. |
| U-003 (documentation list) | Real. Note: the pull request statement would be incomplete, and the stale lines err on the safe side. | `installation.md:746`, `technical-architecture.md:114`, also `README.md:68`. |
| U-004 (judgment on the earlier card) | Holds as a judgment. It is not a finding. A retention-script case for the dangling-link test would be optional. | Task 3 (plan line 96) deletes only "the file this call created". The occupied-name test (plan line 53) covers the hook and defaults steps only. I did not read the earlier card. |
| U-005 (ordering rule dropped) | Real. Medium, not blocking. | No plan task changes if the sentence is added. It binds the scheduling of other work. |
| U-006 (coverage table gaps) | Not a plan defect. At most a Note on the review's own table. One item inside it (the `update` and `doctor` ban) is a Medium plan point. | Variant 2's third finding cites `inferred-requirements.md`, which is not part of the deliverable. |

### Variant 2 Advocate (reviewer-2-card, sonnet)

#### Advocate: Variant 2 (reviewer-2-card, sonnet)

Note on the header: it follows the brief. The card file itself records `model_class: haiku`, `model: claude-haiku-5-5`, `model_observed: gpt-6.1-sol` (variant-2-original.md lines 2-4).

##### Position Summary
The verdict is still FAIL, but not for the reasons my card gave.

- One finding is Blocking: Variant 1's search check on the old function name. My card missed it.
- My two Blocking findings (missing failed-save test, missing work order) are real gaps. Neither meets the Blocking rule. I move both to Medium.
- My third finding is mostly about this review's own requirement table, not the plan. One item in it is a real plan gap: a safety ban from the source is narrowed.

##### Steelman: Variant 1
The strongest case for Variant 1 is this. A plan review should ask one thing: if a worker follows this text, will the work come out right and will its checks tell the truth?

- Variant 1 tested the checks against the real tree. It found that one of the three acceptance checks can fail on a correct change.
- It read the code under the plan's claims. It found that one claim about an existing test is false.
- It saw the missing failed-save test too, and rightly did not block on it. The plan states the behaviour (plan line 158), and the source's own list of sixteen tests has no test for it (source lines 156-171).
- It did not raise the work order. That order binds other pieces of work, not the worker running this plan.

I find this case correct on every point above.

##### Key Strengths Claimed
1. **It read source to plan, not only plan to code.** That direction finds what the plan left out. It found the missing work order (source lines 198-204; plan lines 19-30 name only issues 1773 and 1775) and the narrowed safety ban (below).
2. **The safety ban is narrowed.** Source line 175 says `superclaude install`, `update` and `doctor` are never run by hand on this machine. Plan line 21 bans `install` outright, but bans `update` and `doctor --fix` only against the real home folder. So the plan text permits a by-hand `update` against a temporary home, which the source forbids. No task asks for such a run, so I grade it Medium. The fix is one sentence.
3. **It gave the failed-save gap a usable test.** Make the save raise an operating-system error. Then check unchanged target bytes, unchanged permissions, the kept link, the reported failure and the install of another script. Source line 94 is the rule. Plan lines 168-170 hold no check of it.
4. **It states a verdict.** Variant 1 has no verdict line.

##### Weaknesses in Variant 1
- It did not do a source-to-plan sweep, so it missed the work order and the narrowed ban.
- It gives no verdict line.
- Its list of places that still say "hook scripts get no copy" is also incomplete. `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1667` says "only skill folders and hook scripts get no backup". Neither the plan (line 30) nor Variant 1 lists it.
- It reasons that the test run will not refresh the stale compiled files, and says this is inferred. My own inference: the by-hand run (plan line 170, plain `uv run python`) would rewrite those files. That does not save the check, because Task 2 runs the search earlier (plan line 88).

##### Concessions
- **I missed the search check.** My card said it matched all three acceptance checks to tasks. It did not test whether they can pass. I have now confirmed by content search that `src/superclaude/cli/__pycache__/install_hooks.cpython-311.pyc` and `install_user_setup.cpython-311.pyc` each contain `_backup_path`.
- **Failed-save test: Blocking is wrong.** Following the plan does not lose data. Plan line 158 puts the save inside the existing `try`, before the copy, so an error skips the copy (`src/superclaude/cli/install_hooks.py:292-297`). The source asks for sixteen tests and the plan carries all sixteen. No named check changes. It is a real gap: Medium.
- **Work order: Blocking is wrong.** The worker running this plan is the work that goes first, so nothing it does changes. The order is also written in the other pieces' own specs: `.dev/issues/1766/sub-issues/03-pinned-plugin-and-browser.md:94`, `10-remove-unused-code.md:73` and `11-one-copy-loop.md:103-104`. Medium.
- **Coverage table finding: mostly not a plan finding.** The table is `artifacts/reflect-1/artifacts/inferred-requirements.md`, made by this review run. The plan does not contain it. My own card said several omitted clauses are already addressed by the plan.
- **My "Drift" labels are wrong.** Drift means unapproved departure in finished work. This is a plan review before any code. The missing failed-save test is not even a departure: the plan matches the source's test list, so the gap is the source's. The requirement table is not part of the plan at all. Only the dropped work order and the narrowed ban are places where the plan departs from the source, and both are omissions.

##### Position per difference point
| Point | My position | Evidence in one line |
|---|---|---|
| S-001 verdict line | Variant 2 form is right. The result stays FAIL, on Variant 1's search finding only. Form: Note. | variant-2-original.md line 8 has a verdict; Variant 1 has none. |
| S-002 off-format content | No effect on any finding. My deviation labels add nothing and are misapplied. Note. | Cards are `reflect-pre` (before code); Drift is a label for finished work. |
| C-001 failed-save behaviour | Real gap, Medium. Variant 1 is right not to block. Keep my test description as the fix. | Plan line 158 states the behaviour; plan lines 168-170 do not check it. |
| C-002 review method | Both are needed. Variant 1 found the false check; mine found the omissions. | Plan lines 88 and 169 (Variant 1); source lines 175 and 198-204 (mine). |
| C-003 work order | Real omission, Medium, not Blocking. | Other specs already carry it, for example `10-remove-unused-code.md:73`. |
| X-001 is the missing test blocking | No. I concede. Medium. | Source test table, lines 156-171, has no such test; following the plan is safe. |
| X-002 are the acceptance checks sound | No. Variant 1 is right. | Two plain compiled files on disk contain the searched name. |
| A-001 each rule row needs its own test | False as a coverage standard. A task step that builds the behaviour delivers it. A missing test is Medium. | The rule at source line 92 (a live link without `--force` is skipped) also has no test in the source table. |
| U-001 search check can fail | Real. **Blocking (Decision):** the command of an acceptance check must change. Affected: Task 2 and Task 6 acceptance (plan lines 88, 169). Source line 148 has the same command, so the fault is inherited, but the plan's check is still wrong. Add `-I` or `--exclude-dir=__pycache__`. | Content search: one match in each of the two `.cpython-311.pyc` files named above. |
| U-002 false claim about the permission test | Real, Medium. The test still passes and its message still contains "could not", so no outcome changes. | The test makes `.claude` read-only (`tests/cli/test_install_hooks.py:468-469`); creating `hooks` fails first (`install_hooks.py:195-198`). |
| U-003 incomplete list of stale doc lines | Real, Medium. The pull request text would be incomplete. A third missed place should be added too. | `installation.md:746`, `technical-architecture.md:114`, and `SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1667`. |
| U-004 judgment on the retention concern | Agree with the substance. Not a finding against the plan. No grade. | Plan line 96 deletes only "the file this call created"; a taken name creates none. |
| U-005 work order dropped | Real, Medium (down from my Blocking). Add one constraint line. | Plan lines 19-30 versus source lines 198-204. |
| U-006 table leaves out clauses | Not a plan finding (Note about the review's own table), except source line 175, which is real and Medium. | Plan line 21 versus source line 175. |

Not checked: I ran no tests, no installer and no shell command. Statements about runtime behaviour come from reading the code, except where marked inferred.

## Round 2: Rebuttals

### Variant 1 Rebuttal (fresh advocate, sonnet)

#### Rebuttal: Variant 1 (reviewer-1-card, sonnet)

##### Response to criticisms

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

##### Updated assessment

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

##### Agreed fixes

1. **U-001 / X-002 (Blocking).** At plan lines 88 and 169, replace the command with `grep -rnI "_backup_path" src/ tests/` and add: "`-I` skips compiled cache files; the source's command (source line 148) lacks it and reports stale `.pyc` files."

2. **C-001 / X-001 (Medium).** Add to Task 1 a test `test_linked_hook_script_whose_save_fails_is_not_written`: a live link whose file differs from the shipped one, `force=True`, and `shutil.copy2` made to raise `OSError` only when the destination name contains `.bak.`. Assert: result `False`, the script is named as failed, the link is still a link, the target's bytes and mode are unchanged, and another script is installed. Change the "sixteen" wording at plan lines 36 and 66 to include it, and name the test at plan line 168. The narrow trigger matters: `install_keep` and `install_hooks` use the same `shutil`, so a blanket failure would also fail the later copy and hide a swallowed error.

3. **C-003 / U-005 (Medium).** Add to Constraints: "This work goes first and does not run in parallel with deliverables 3 (pinned default plugin and browser install), 10 (remove unused code) or 11 (one copy loop), which share files (source lines 198-202)."

4. **New, source line 175 (Medium).** Add to plan line 22: "`superclaude install`, `update` and `doctor` are never run by hand on this machine, with any home folder."

5. **U-002 (Medium).** At plan line 84, replace "whose read-only folder now fails at the backup with a message that still contains "could not"" with: "which keeps passing but never reaches the backup: its read-only folder makes creating the `hooks` folder fail first (`install_hooks.py:195-198`)."

6. **U-003 (Medium).** At the end of plan line 30, list every unedited place, not two: `README.md:68`; `docs/getting-started/installation.md:746`; `docs/developer-guide/technical-architecture.md:114`; `docs/reference/troubleshooting.md:163`; `docs/user-guide/flags.md:358`; `docs/user-guide/how-we-work.md:3`; `src/superclaude/core/HOW-WE-WORK.md:3`; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:3`; `docs/onboarding/ironclaude-onboarding.html:510`; `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:368,1282,1335,1624,1667,1883,1884,1887,1890`. Do not edit them; Task 7 limits documentation edits to the upgrade guide.

##### New evidence

- **The stale files are confirmed by content search.** `_backup_path` is present in `src/superclaude/cli/__pycache__/install_hooks.cpython-311.pyc`, `install_user_setup.cpython-311.pyc` and `install_hooks.cpython-311-pytest-9.2.0.pyc`. The other two files come from the orchestrator's run. In `src/` and `tests/` source text, my search found exactly the seven lines Task 2 removes or renames.
- **`make verify-sync` imports the package** (`Makefile:361`). Neither side had this. It is why Task 6 will probably pass while Task 2 does not.
- **The stale documentation set is 18 lines.** Two are on plan line 30 and 16 are missing (fix 6). Three of the missing ones are the routing guide (`HOW-WE-WORK.md` and its two copies). Nine are in one technical reference. Task 7 separately handles `upgrading.md:68,458`, and Task 6 handles `install_keep.py:8-9`. `CHANGELOG.md:409,516` are history entries and need nothing. Each listed line was matched by content search. I searched for the usual wordings, so a differently worded statement could still be missed.
- **The permission test claim is confirmed.** The fixture creates only `home/.claude` (`tests/cli/test_install_hooks.py:146-147`), the test makes it read-only (`:468-469`), and `install_hooks.py:195-198` returns "Could not create hooks dir", which satisfies the assertion at `:479`.
- **The failed-save behaviour is safe by construction.** The copy sits in a `try` that catches `OSError` (`install_hooks.py:292-297`), and `backup_if_differs` raises before it returns (`install_keep.py:50-52`).

Not checked: I ran no commands, tests or installer. The shell output about `grep` is the orchestrator's observation, not mine.

### Variant 2 Rebuttal (fresh advocate, sonnet)

#### Rebuttal: Variant 2 (reviewer-2-card, sonnet)

"Plan line N" means TASK-WF-plan02SafeSettin-20261225-140426.md. "Source line N" means source.md. Product paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1766/. I ran no commands, tests or installer. Anything about runtime behaviour is marked "inferred".

##### Response to criticisms

**1. "grep in this shell is ugrep with -I, so the search check is only Medium."** This does not hold. The orchestrator ran the command after Round 1: `grep` is `/usr/bin/grep`, and it prints five "binary file matches" lines today. I keep **Blocking (Decision)**.

What is true at each check:

- **Task 2 (plan line 88).** The check fails. Before it, the plan runs only pytest (plan line 87). Pytest writes its own tagged compiled files (`*-pytest-9.2.0.pyc`), so it should refresh those for the two edited modules and not the plain ones (inferred: the tagged files exist, and pyproject.toml:70-71 registers the package as a pytest plugin). `install_hooks.cpython-311.pyc` and `install_user_setup.cpython-311.pyc` still hold the old name. `tests/cli/__pycache__/test_install_hooks.cpython-311-pytest-9.2.0.pyc` also holds it until `test_install_hooks.py` runs again (plan line 89, listed after the search). So an executor reading "prints nothing" sees two or three `grep: ... binary file matches` lines and exit code 0 (inferred).
- **Task 6 (plan line 169).** The check should pass (inferred). Task 3 runs `make verify-sync` (plan line 103). Makefile:361 does a plain Python import of `install_hooks`. That import goes through `src/superclaude/cli/__init__.py:13`, `main.py:588`, `issue_watch/cli.py:31` and `issue_watch/launch.py:24`, which imports `install_user_setup`. Both plain compiled files get rebuilt from the edited source. Neither Round 1 statement saw this. It also means my side's Round 1 point, that the by-hand run is what rewrites them, was incomplete.

The grade stands because the check is wrong at its first use. Correcting it changes the command of a named acceptance check (source check 3, source line 148). That the source has the same command does not change the grade. The weakest point of this grade: the failure clears itself later, and an executor could explain the lines away. But explaining output away is not what "prints nothing" says.

**2. "Any added test would make every missing test blocking."** Agreed. The failed-save test stays Medium. The plan states the safe behaviour (plan line 158), and the current code shape makes it safe: the copy sits in one `try` (`install_hooks.py:292-297`) and the helper raises before it returns (`install_keep.py:50-52`).

**3. "The list of stale lines is only a Note."** I disagree. The list is the content of a statement the pull request makes (plan line 30). Missing most of it is a fault of substance, not of wording. It is not Blocking: the source's file list (source lines 114-120) names only `upgrading.md:69`, so no required deliverable rests on it.

**4. Criticisms of my card that I concede.** The "Drift" labels were wrong. The coverage table is an input of this review, not part of the plan. I missed the search check.

**5. The ban on manual update and doctor (source line 175 against plan line 21).** Real. Plan line 22 copies the first sentence of source line 175 and drops the second. Plan line 21 bans `install` outright, but bans `update` and `doctor --fix` only against the real home. **Medium**, not Blocking (Safety): no plan step runs either command by hand. The by-hand check (plan line 170) calls Python functions, so following the plan as written does nothing outside the source's limits. One could argue Safety because it is a safety rule. The grading rule asks what following the text would do.

##### Updated assessment

"Changed" means changed from my side's Round 1 statement.

| Point | Final position | Changed | Evidence |
|---|---|---|---|
| S-001 verdict | **FAIL**, on one Blocking finding (U-001). Everything else is Medium or Note. | No | Plan line 88 fails on a correct change. |
| S-002 extra text in the cards | Note | No | Changes no finding. |
| C-001 failed save of a linked hook | Real gap, Medium. Exact test below. | No (now specified) | Source line 94; plan lines 158 and 168-170. |
| C-002 review method | Both are needed. Not a finding. | No | Code reading found the search check; source reading found the dropped limits. |
| C-003 work order | Real omission, Medium | No | Plan line 24 against source lines 198-202. |
| X-001 is the missing test blocking | No. Medium. | No | Source test table (lines 154-171) has no such test; the plan's text gives safe behaviour. |
| X-002 are the acceptance checks sound | No. The search check fails at Task 2 and should pass at Task 6. | Yes (Task 6 detail) | Makefile:361; `issue_watch/launch.py:24`. |
| A-001 each source rule needs its own test | Rejected as a standard. A missing test is Medium. | No | Source line 92 (live link without `--force`) has no test in the table either. |
| U-001 search check | **Blocking (Decision)** | No | Orchestrator's run output; plan lines 88 and 169. |
| U-002 claim about `test_case_6` | Real, Medium. The test still passes and nothing rests on the explanation. | No | The test writes `settings.json` and makes `.claude` read-only (`tests/cli/test_install_hooks.py:466-469`); creating `hooks` fails first (`install_hooks.py:195-198`). |
| U-003 list of stale "no copy" lines | Real, **Medium**. The plan names 2 unedited lines; 16 more exist. | Yes (much longer list) | See "New evidence". |
| U-004 judgment on the retention concern | Agreed. Not a finding. | No | Plan line 96 deletes only "the file this call created". |
| U-005 work order dropped | Same as C-003: Medium | No | The other specs in `.dev/issues/1766/sub-issues/` carry the order too: `03-pinned-plugin-and-browser.md:94`, `10-remove-unused-code.md:73`, `11-one-copy-loop.md:103-104`. |
| U-006 coverage table gaps | Note on the review's own table. Its one plan point is the line 175 finding. | No | The table is not part of the plan. |
| New: source line 175 | Real, Medium | No | Plan lines 21-22. |

##### Agreed fixes

**F-A (Blocking, search check).** Plan lines 88 and 169: replace the command with `grep -rnI "_backup_path" src/ tests/`. Add at line 88: "(`-I` skips compiled files; this is the source's check 3 with that one option added.)"

**F-B (Medium, failed-save test).** Four edits.

1. Plan line 36: "with the sixteen tests of the source's "Failing-first tests" table" becomes "with the sixteen tests of the source's "Failing-first tests" table and one more for source line 94".
2. Plan, new bullet after line 63:

> `test_linked_hook_script_whose_save_fails_is_not_written`: `hooks/freshness-pre-edit.sh` is a live link to a file under `tmp_path` whose content differs from the shipped one and whose mode is 644. `shutil.copy2` as seen by `superclaude.cli.install_keep` is wrapped: when the source argument is the link path it records the call and raises `OSError("disk full")`; every other call goes to the real function. Then `install_hooks(<tmp settings path>, force=True)`. Assert: (1) the wrapper raised exactly once; (2) the linked file's bytes are unchanged; (3) its mode is still 644; (4) the link is still a link to the same path; (5) the result is `False`; (6) the message contains `freshness-pre-edit.sh: disk full`; (7) `hooks/freshness-post-read.sh`, a later script in the list, is installed with the shipped content.

3. Plan line 66: "sixteen test functions" becomes "seventeen test functions".
4. Plan line 168: after "including", name `test_linked_hook_script_whose_save_fails_is_not_written` along with the two hook tests already there.

Why this shape: the real `backup_if_differs` runs, so the test does not depend on how the implementer imports it. The update copy has the shipped file as its source, so the wrapper only hits the save. On today's code no save happens and the file is overwritten, so the test fails first (inferred from `install_hooks.py:292-297`). Do not assert that no partial copy is left: the existing helper does not delete one (`install_keep.py:50-52`), and the source's cleanup rule is for settings backups (source line 41).

**F-C (Medium, work order).** Add to "Constraints": "This work goes before deliverables 3 (pinned default plugin and browser install), 10 (remove unused code) and 11 (one copy loop) of issue 1766, and never runs alongside them (source lines 198-202)."

**F-D (Medium, ban on manual commands).** Add at the end of plan line 22: "`superclaude install`, `update` and `doctor` are never run by hand on this machine."

**F-E (Medium, permission test claim).** Plan line 84: replace "whose read-only folder now fails at the backup with a message that still contains "could not"" with "whose read-only folder stops the run earlier, when the hooks folder is created (`install_hooks.py:195-198`), so it does not reach the backup; its message contains "could not"".

**F-F (Medium, stale lines).** Plan line 30: replace the two-item list after "were not edited:" with: `README.md:68`; `docs/reference/troubleshooting.md:163`; `docs/user-guide/flags.md:358`; `docs/user-guide/how-we-work.md:3`; `docs/getting-started/installation.md:746`; `docs/developer-guide/technical-architecture.md:114`; `docs/onboarding/ironclaude-onboarding.html:510`; `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:368, 1282, 1335, 1624, 1667, 1883, 1884, 1887, 1890`; `src/superclaude/core/HOW-WE-WORK.md:3`; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:3`. No other doc is edited, so Task 7 does not change.

##### New evidence

- **Task 3 refreshes both plain compiled files.** Makefile:361, inside `verify-sync`, imports `install_hooks`, and the package's import chain loads `install_user_setup` too (path given above). So the search check fails at Task 2 and should pass at Task 6. Inferred from the code, not run.
- **The "no copy" rule is stated in 18 lines that the plan leaves unedited, not 2.** I read each line named in F-F. Task 7 handles `upgrading.md:68` and `:458`, and Task 6 handles `install_keep.py:8-9`; those are not counted.
- **One of them is the installed routing guide.** `src/superclaude/core/HOW-WE-WORK.md:3` is copied to `~/.claude/HOW-WE-WORK.md`, where agents read it. The stale text errs on the safe side: it tells the user to copy a changed hook script first.
- **The technical reference asks to be updated on installer changes.** `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:155` says to update it "when the contract, a hook script, a launcher, the installer or the Orca-facing behavior changes". Neither the source nor the plan names that file, so I do not raise the grade.
- **Left out of the list on purpose:** `CHANGELOG.md:409` and `:516` (release history) and the dated reports under `docs/testing/`.
- **Limit of the search:** it was a phrase search over `docs/`, the root Markdown files, `src/` and `plugins/`. A line that states the rule in other words could be missed.

## Round 2.5: Invariant Probe

16 items probed: 5 UNADDRESSED (0 HIGH, 1 MEDIUM, 4 LOW) and 11 ADDRESSED. Table in invariant-probe.md.

No HIGH-severity UNADDRESSED invariant: convergence is not blocked.

WARNING: 1 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-001
It does not block convergence; it is carried into the merged verdict as a Medium follow-up.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L2 | Variant 2 | 95% | Both advocates: a stated verdict is easier to act on. Its result (FAIL) holds, but on Variant 1's finding, not on its own two blocking findings. |
| S-002 | L1 | Neither (tie) | 95% | Both cards carry a status table; Variant 2's deviation labels were withdrawn by its own advocate. A Note for both. |
| C-001 | L3 | QUALIFY (both) | 92% | The gap is real and Medium (Variant 1's grade); the fix is Variant 2's test, made exact in Round 2. |
| C-002 | L2 | QUALIFY (both) | 90% | Reading the code found the failing check and the false claim; reading the source against the plan found the dropped order and the narrowed ban. |
| C-003 | L2 | Variant 2 | 90% | Only Variant 2 raised the ordering rule of source lines 198-202; both advocates grade it Medium, not blocking. |
| X-001 | L3 | Variant 1 | 93% | Both advocates in both rounds: not blocking. The plan states the safe behaviour at plan line 158 and the source's own test list (lines 154-171) holds no such test. |
| X-002 | L2 | Variant 1 | 97% | Run output: the shell's grep is /usr/bin/grep and reports the stale compiled files; the check fails at Task 2 on a correct change. Variant 2's advocate conceded in Round 1. |
| A-001 | L3 | QUALIFY (both) | 90% | Rejected as a ground for blocking; kept as a ground for Medium where a user's file can be overwritten. |

Dispositions of the unique contributions after Round 2 (both advocates agree on every row): U-001 real, blocking (Decision); U-002 real, Medium; U-003 real, Medium, and the list grows from 2 places to 18; U-004 holds as a judgment, no finding (one optional test case); U-005 real, Medium (Variant 2's blocking flag withdrawn by its own advocate in Round 1); U-006 a Note on the review's own table, except its one plan point (source line 175 against plan lines 21-22), which is real and Medium.

## Convergence Assessment

- Points resolved: 8 of 8
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (S-002), L2 (S-001, C-002, C-003, X-002), L3 (C-001, X-001, A-001): all covered, no forced round
- Status: CONVERGED
- Unresolved points: none
