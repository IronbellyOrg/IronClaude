## Advocate: Variant 2 (reviewer-2-card, sonnet)

Note on the header: it follows the brief. The card file itself records `model_class: haiku`, `model: claude-haiku-5-5`, `model_observed: gpt-6.1-sol` (variant-2-original.md lines 2-4).

### Position Summary
The verdict is still FAIL, but not for the reasons my card gave.

- One finding is Blocking: Variant 1's search check on the old function name. My card missed it.
- My two Blocking findings (missing failed-save test, missing work order) are real gaps. Neither meets the Blocking rule. I move both to Medium.
- My third finding is mostly about this review's own requirement table, not the plan. One item in it is a real plan gap: a safety ban from the source is narrowed.

### Steelman: Variant 1
The strongest case for Variant 1 is this. A plan review should ask one thing: if a worker follows this text, will the work come out right and will its checks tell the truth?

- Variant 1 tested the checks against the real tree. It found that one of the three acceptance checks can fail on a correct change.
- It read the code under the plan's claims. It found that one claim about an existing test is false.
- It saw the missing failed-save test too, and rightly did not block on it. The plan states the behaviour (plan line 158), and the source's own list of sixteen tests has no test for it (source lines 156-171).
- It did not raise the work order. That order binds other pieces of work, not the worker running this plan.

I find this case correct on every point above.

### Key Strengths Claimed
1. **It read source to plan, not only plan to code.** That direction finds what the plan left out. It found the missing work order (source lines 198-204; plan lines 19-30 name only issues 1773 and 1775) and the narrowed safety ban (below).
2. **The safety ban is narrowed.** Source line 175 says `superclaude install`, `update` and `doctor` are never run by hand on this machine. Plan line 21 bans `install` outright, but bans `update` and `doctor --fix` only against the real home folder. So the plan text permits a by-hand `update` against a temporary home, which the source forbids. No task asks for such a run, so I grade it Medium. The fix is one sentence.
3. **It gave the failed-save gap a usable test.** Make the save raise an operating-system error. Then check unchanged target bytes, unchanged permissions, the kept link, the reported failure and the install of another script. Source line 94 is the rule. Plan lines 168-170 hold no check of it.
4. **It states a verdict.** Variant 1 has no verdict line.

### Weaknesses in Variant 1
- It did not do a source-to-plan sweep, so it missed the work order and the narrowed ban.
- It gives no verdict line.
- Its list of places that still say "hook scripts get no copy" is also incomplete. `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1667` says "only skill folders and hook scripts get no backup". Neither the plan (line 30) nor Variant 1 lists it.
- It reasons that the test run will not refresh the stale compiled files, and says this is inferred. My own inference: the by-hand run (plan line 170, plain `uv run python`) would rewrite those files. That does not save the check, because Task 2 runs the search earlier (plan line 88).

### Concessions
- **I missed the search check.** My card said it matched all three acceptance checks to tasks. It did not test whether they can pass. I have now confirmed by content search that `src/superclaude/cli/__pycache__/install_hooks.cpython-311.pyc` and `install_user_setup.cpython-311.pyc` each contain `_backup_path`.
- **Failed-save test: Blocking is wrong.** Following the plan does not lose data. Plan line 158 puts the save inside the existing `try`, before the copy, so an error skips the copy (`src/superclaude/cli/install_hooks.py:292-297`). The source asks for sixteen tests and the plan carries all sixteen. No named check changes. It is a real gap: Medium.
- **Work order: Blocking is wrong.** The worker running this plan is the work that goes first, so nothing it does changes. The order is also written in the other pieces' own specs: `.dev/issues/1766/sub-issues/03-pinned-plugin-and-browser.md:94`, `10-remove-unused-code.md:73` and `11-one-copy-loop.md:103-104`. Medium.
- **Coverage table finding: mostly not a plan finding.** The table is `artifacts/reflect-1/artifacts/inferred-requirements.md`, made by this review run. The plan does not contain it. My own card said several omitted clauses are already addressed by the plan.
- **My "Drift" labels are wrong.** Drift means unapproved departure in finished work. This is a plan review before any code. The missing failed-save test is not even a departure: the plan matches the source's test list, so the gap is the source's. The requirement table is not part of the plan at all. Only the dropped work order and the narrowed ban are places where the plan departs from the source, and both are omissions.

### Position per difference point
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
