# Sub-issue 03 of issue 1775: The guard closes two text gaps

## In plain words

Background: The main guard can be fooled in two ways: adding the word `gh` to a command hides a merge call, and changing into the `.git` folder first hides an edit of its settings. This sub-issue closes both.

What each answer does: No answer needed.

Risks: The guard version goes up again, so governed sessions stop on a machine until a person reinstalls. A commit message that holds the words `cd .git` is refused afterwards.

## Issue text

Parent: issue 1775 (the audit follow-up on the hook scripts). Deliverable D3 of `.dev/issues/1775/design-spec.md`. Hook paths are under `src/superclaude/hooks/scripts/` unless a full path is shown.

- **Delivers:** adding the word `gh` no longer hides a merge call, and changing into `.git` first no longer hides an edit of its config or hooks.
- **Findings:** C-0700, C-0701 (FR-4, FR-5).
- **Files:** `launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`, `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/skills/test_issue_orca_worktree.py`, `docs/designs/sc-issue-launch-level-hook.md` (section 5.1 rule H5, section 5.1 Tamper, section 16 residual risks), and the plugin copy of the guard.
- **Extra files:**
  - `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: holds the guard version constant.
  - `tests/skills/test_issue_orca_worktree.py`: pins that constant.
  - `docs/designs/sc-issue-launch-level-hook.md`: records the rules and their limits.
  - The plugin copy of `launch-level-guard.sh`: the equality tests require it to match.
- **Rule for C-0700:** set the "a `gh` command is here" flag only when the `gh` word is the program of its command part, which the guard already works out as `LL_CP`.
- **Rule for C-0701:** refuse, as tampering, when the first word after `cd` or `pushd` that does not start with `-` has `.git` as a whole path part, compared in lower case.
- **What changes:** the two rules above. The version line is raised by one from its current value, with the constant, the pinned tests and the plugin copy of the guard, in the same change.
- **Written limits in the design document:** the guard does not see a folder held in a variable, wildcards, a quoted folder name with a space, other ways into the folder (`env -C`, `find -execdir`), `git rev-parse --git-dir`, scripts, or an address held in a variable for the `gh` word rule. A message or commit text that holds the words `cd .git` is refused too.
- **Failing-first tests:** each of these passes the guard today and must be refused at all four levels:
  - `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` (merge message).
  - `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` (GitHub write message).
  - `cd .git && echo x >> config`, `cd /repo/.git && mv hooks old`, `pushd .git; cp /tmp/x hooks/` and `cd .git && ls` (tamper message).
- **Tests that must pass before and after:** `gh api repos/o/r/pulls/5`, `flock /tmp/l gh mm 5` (the accepted case C-0699), `cd .github && cat config.yml` and `git clone /tmp/r.git` stay allowed, each with a test.
- **Acceptance checks:** all guard tests pass, no existing allowed case changes its verdict, and the design document names the limits above.
- **Needs first:** D1 (same file). **Parallel with:** D2, D5 to D11. **Estimate:** 3 hours.
- **Stop and ask:** none. The pull request says that the new version line stops governed launches on a machine until a person reinstalls.

## Rules that apply to this sub-issue

- No change may make a guard refuse less. If one seems needed, stop and ask.
- Each test of new behaviour is run and seen to fail before the fix.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No test is deleted, loosened or skipped to let a change through.
- Only the files named above change. A further file needs a new line under "Extra files" first.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged.
- `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit.
- The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. Its body names this sub-issue on one line with "Refs".

## Notes added after the merge

- Extra file added after the merge: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, because it records each guard version change (the same reason as in sub-issue 01).

## Regeneration 1: what the first plan got wrong

The first plan for this sub-issue (package `TASK-WF-plan03GuardTextG-20261226-102423`) failed its review on 2026-12-26 with 4 blocking findings. This section is part of the source for the replacement plan, and where it differs from the text above, this section wins. The review report is `.dev/reflect/pre-plan03GuardTextG-20261226103500/REPORT.md`. "The guard" is `src/superclaude/hooks/scripts/launch-level-guard.sh` at commit 71565a9fd. "Run" marks a fact observed by running that unchanged guard through the test helpers with a temporary home folder and made-up input; every other fact was read from the file.

The tracking rule changed after this text was written: the sub-issue is now called "issue 1775, part 03", and the line in the pull request body is `Refs IronbellyOrg/IronClaude#1775 (part 03)`, with no closing word (Fixes, Closes, Resolves).

Facts settled by the review:

- The sentence above that `git clone /tmp/r.git` stays allowed is wrong about today's guard. Run: the guard refuses it at all four levels with exit status 2 and its unknown-command message (message id `LL-UNKNOWN`). `clone` is not in the guard's list of allowed git subcommands (guard line 854), a subcommand no line of that list names is classed unknown (line 858), and unknown is refused at every level (line 965). Making it allowed would make the guard refuse less.
- Run: the six failing-first commands above are allowed today at all four levels, and so are `cd -P .git && ls`, `cd .GIT && ls` and `cd sub/.git/info && ls`. `gh api repos/o/r/pulls/5`, `flock /tmp/l gh mm 5`, `cd .github && cat config.yml`, `cd src && ls`, `cd`, `cd -` and `pushd` are allowed today at all four levels.
- The guard has six test files: `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/hooks/test_launch_level_guard_registration.py`, `tests/hooks/test_launch_level_guard_speed.py`, `tests/hooks/test_launch_level_guard_with_identity.py` and `tests/hooks/test_launch_level_guard_worker.py`. The design document is read by the first three (`tests/hooks/test_launch_level_guard.py:76`, `tests/hooks/test_launch_level_guard_l2_tokens.py:157`, `tests/hooks/test_launch_level_guard_registration.py:22`). The technical reference is read by `tests/skills/test_confirmation_channels.py:427`. The speed test depends on machine load.
- The design document says "the guard and claim preflight require `# launch-level-guard-version: 5`" (`docs/designs/sc-issue-launch-level-hook.md:36`); the guard is at version 7 (guard line 10). The technical reference row says the claim script's preflight "requires exactly that version 7 line" (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230`). The design has other statements that lag the script and that this part does not touch (for example its Escape rule at line 178 names the program `orca` only).
- Three guides outside the file list say the guard is at version 7: `docs/developer-guide/branch-protection.md:133` (as a precondition of a procedure), `docs/developer-guide/release-pipeline.md:56` and `docs/user-guide/freshness-hooks.md:62`.
- The guard turns `>` and `<` into spaces (line 552), cuts command parts at `&`, `;`, `|`, brackets and line breaks (line 551), and deletes backslashes (line 546). Run: `cd 2>/dev/null .git && echo x >> config`, `cd >/dev/null .git && ls`, `cd 2>&1 .git && ls` and a `cd` followed by a backslash, a line break and `.git` are allowed today at all four levels; bash enters the folder in the three redirection forms. The rule for C-0701 above (the first later word that does not start with `-`) does not catch them.
- Run: `>gh curl -o view -X PUT https://api.github.com/repos/o/r/pulls/1/merge` and `sudo -u gh curl -o view -X PUT https://api.github.com/repos/o/r/pulls/1/merge` are allowed today at all four levels, while the same command without the `gh` word is refused as a merge at all four. In both the guard takes `gh` for the program (line 552 blanks the `>`; line 745 skips the option `-u`), so the rule for C-0700 above does not catch them. These are gaps of today's guard.
- The guard sets the flag and resets three values on one line: `LL_SGH=1 LL_GG= LL_GA= LL_HV=0` (line 769). The flag `LL_SGH` appears only at lines 741, 769 and 861. Run: `gh pr view 1; echo gh pr merge 5` is refused as a merge today at all four levels.
- Run: `cd .git && git commit -m x` is refused today as a commit at three levels (W, WA, F) and allowed at the fourth (FS). After the rule for C-0701 it gets the tamper message at all four.
- The guard runs with unset variables as errors (line 14). The test helper's default script path is fixed (`tests/hooks/test_launch_level_guard.py:134`), and the guard allows every session that has no launch record.
- The prerequisite D1 is met: the guard matches the program name `orca-ide` (line 600).

Blocking findings the replacement plan must fix:

- M1: the plan listed `git clone /tmp/r.git` under "stay allowed". Fix: the row is tested as "keeps today's refusal": the unknown-command message at all four levels, before and after the change (the constant `UNKNOWN` of `tests/hooks/test_launch_level_guard_l2_tokens.py`). `clone` is never added to the guard's list. The plan's constraints say that it departs from the sentence above on this one row and why, and the pull request notes name the departure.
- M2: "all guard tests pass" had no run for four of the six guard test files, the command for "tests that read the documents" left out the registration test and the confirmation channels test, and no run before the change was recorded. Fix: the first task records one run, before any change, of all six guard test files, `tests/skills/test_issue_orca_worktree.py` and `tests/skills/test_confirmation_channels.py`; the tasks that change the guard and the version run the same set; the document task's command names the tests that read the two documents; the plan says that the one full test run before the commit covers every other test that reads or installs the guard.
- M3: the notes for the pull request text omitted the "Refs" line. Fix: the notes hold five parts, the fifth being the line `Refs IronbellyOrg/IronClaude#1775 (part 03)` with no closing word.
- M4: the document task required every statement about the guard to match the changed script, while the design paragraph at line 36 says version 5 is required and the technical reference row would still say version 7 is required. Fix: the document task adds the current required line (version 8, with versions 6 and 7 as the steps between) to that design paragraph and keeps its history; in the technical reference row the sentence on what the preflight requires names version 8, and the history of versions 6 and 7 stays; the acceptance check is scoped to the statements the task writes or changes and to that paragraph.

Medium findings the replacement plan must not repeat:

- M5: the three guides that state version 7 are outside the file list. The plan does not edit them unless the coordinator's approval message for the plan names them as extra files; otherwise the pull request notes list them as a follow-up.
- M6: the forms of `cd` with a redirection or a line continuation before the folder name are limits that were not written down. The plan adds them to the written limits (constraints and design section 16). The rule itself stays the source's rule.
- M7: the two `gh` forms above (a `gh` word that is a redirection target placed before the program; a `gh` word that is the value of a wrapper option) are added to the written limits, and the pull request notes report them as gaps that exist today. The plan's goal line must not read as if every way of adding the word `gh` were closed.
- M8: the task that changes the flag names the three resets and says they stay on every `gh` word; only the value given to `LL_SGH` depends on the position. A row `gh pr view 1; echo gh pr merge 5` expecting the merge message is added to the tests that pass before and after.
- M9: the old-against-new comparison allows two kinds of difference, each explained by one of the two rules: "allowed before, refused now" and "refused before and now, with a different message". Each stored input is replayed at all four levels with that input's session id bound. The summary gives the number of refused inputs for the old and the new script, both above zero, and the replay includes one input known to be refused. The plan names how the inputs are recorded without changing a repository file.
- M10: the rule for `cd` says that when no later word without a leading `-` exists nothing is added; `cd`, `cd -` and `pushd` alone are added to the rows that stay allowed.

Notes, for the record only:

- M11: the review's own coverage table had no row for the prerequisite D1, and the two reviewer cards mixed severity words.

## Revision 1

- Replaces package: TASK-WF-plan03GuardTextG-20261226-111512 (archived under .dev/tasks/archive/TASK-WF-plan03GuardTextG-20261226-111512/)
- Review report: .dev/reflect/pre-plan03GuardTextG-20261226112100/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan03GuardTextG-20261226-120201 (archived under .dev/tasks/archive/TASK-WF-plan03GuardTextG-20261226-120201/)
- Review report: .dev/reflect/rereview-plan03GuardTextG-20261226-3/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
