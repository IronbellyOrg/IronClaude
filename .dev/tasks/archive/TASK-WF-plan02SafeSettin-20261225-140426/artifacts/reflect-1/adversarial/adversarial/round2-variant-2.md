## Rebuttal: Variant 2 (reviewer-2-card, sonnet)

"Plan line N" means TASK-WF-plan02SafeSettin-20261225-140426.md. "Source line N" means source.md. Product paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1766/. I ran no commands, tests or installer. Anything about runtime behaviour is marked "inferred".

### Response to criticisms

**1. "grep in this shell is ugrep with -I, so the search check is only Medium."** This does not hold. The orchestrator ran the command after Round 1: `grep` is `/usr/bin/grep`, and it prints five "binary file matches" lines today. I keep **Blocking (Decision)**.

What is true at each check:

- **Task 2 (plan line 88).** The check fails. Before it, the plan runs only pytest (plan line 87). Pytest writes its own tagged compiled files (`*-pytest-9.2.0.pyc`), so it should refresh those for the two edited modules and not the plain ones (inferred: the tagged files exist, and pyproject.toml:70-71 registers the package as a pytest plugin). `install_hooks.cpython-311.pyc` and `install_user_setup.cpython-311.pyc` still hold the old name. `tests/cli/__pycache__/test_install_hooks.cpython-311-pytest-9.2.0.pyc` also holds it until `test_install_hooks.py` runs again (plan line 89, listed after the search). So an executor reading "prints nothing" sees two or three `grep: ... binary file matches` lines and exit code 0 (inferred).
- **Task 6 (plan line 169).** The check should pass (inferred). Task 3 runs `make verify-sync` (plan line 103). Makefile:361 does a plain Python import of `install_hooks`. That import goes through `src/superclaude/cli/__init__.py:13`, `main.py:588`, `issue_watch/cli.py:31` and `issue_watch/launch.py:24`, which imports `install_user_setup`. Both plain compiled files get rebuilt from the edited source. Neither Round 1 statement saw this. It also means my side's Round 1 point, that the by-hand run is what rewrites them, was incomplete.

The grade stands because the check is wrong at its first use. Correcting it changes the command of a named acceptance check (source check 3, source line 148). That the source has the same command does not change the grade. The weakest point of this grade: the failure clears itself later, and an executor could explain the lines away. But explaining output away is not what "prints nothing" says.

**2. "Any added test would make every missing test blocking."** Agreed. The failed-save test stays Medium. The plan states the safe behaviour (plan line 158), and the current code shape makes it safe: the copy sits in one `try` (`install_hooks.py:292-297`) and the helper raises before it returns (`install_keep.py:50-52`).

**3. "The list of stale lines is only a Note."** I disagree. The list is the content of a statement the pull request makes (plan line 30). Missing most of it is a fault of substance, not of wording. It is not Blocking: the source's file list (source lines 114-120) names only `upgrading.md:69`, so no required deliverable rests on it.

**4. Criticisms of my card that I concede.** The "Drift" labels were wrong. The coverage table is an input of this review, not part of the plan. I missed the search check.

**5. The ban on manual update and doctor (source line 175 against plan line 21).** Real. Plan line 22 copies the first sentence of source line 175 and drops the second. Plan line 21 bans `install` outright, but bans `update` and `doctor --fix` only against the real home. **Medium**, not Blocking (Safety): no plan step runs either command by hand. The by-hand check (plan line 170) calls Python functions, so following the plan as written does nothing outside the source's limits. One could argue Safety because it is a safety rule. The grading rule asks what following the text would do.

### Updated assessment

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

### Agreed fixes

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

### New evidence

- **Task 3 refreshes both plain compiled files.** Makefile:361, inside `verify-sync`, imports `install_hooks`, and the package's import chain loads `install_user_setup` too (path given above). So the search check fails at Task 2 and should pass at Task 6. Inferred from the code, not run.
- **The "no copy" rule is stated in 18 lines that the plan leaves unedited, not 2.** I read each line named in F-F. Task 7 handles `upgrading.md:68` and `:458`, and Task 6 handles `install_keep.py:8-9`; those are not counted.
- **One of them is the installed routing guide.** `src/superclaude/core/HOW-WE-WORK.md:3` is copied to `~/.claude/HOW-WE-WORK.md`, where agents read it. The stale text errs on the safe side: it tells the user to copy a changed hook script first.
- **The technical reference asks to be updated on installer changes.** `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:155` says to update it "when the contract, a hook script, a launcher, the installer or the Orca-facing behavior changes". Neither the source nor the plan names that file, so I do not raise the grade.
- **Left out of the list on purpose:** `CHANGELOG.md:409` and `:516` (release history) and the dated reports under `docs/testing/`.
- **Limit of the search:** it was a phrase search over `docs/`, the root Markdown files, `src/` and `plugins/`. A line that states the rule in other words could be missed.
