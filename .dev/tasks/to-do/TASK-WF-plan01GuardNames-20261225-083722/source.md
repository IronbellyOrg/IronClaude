# Sub-issue 01 of issue 1775: Both guards recognise `orca-ide`

## In plain words

Background: Two safety guards only know the program name `orca`. On machines where the program is called `orca-ide` (its default name), a governed session (one started under a limit on what it may do) can start other agents, and anyone can create a worktree without an agent. This sub-issue teaches both guards the second name.

What each answer does: No answer needed.

Risks: After the merge, new governed sessions stop on every machine until a person reinstalls the hooks. Text that only mentions `orca-ide` is refused in governed sessions afterwards, as text with `orca` is today.

## Issue text

Parent: issue 1775 (the audit follow-up on the hook scripts). Deliverable D1 of `.dev/issues/1775/design-spec.md`. Hook paths are under `src/superclaude/hooks/scripts/` unless a full path is shown.

- **Delivers:** a governed session can no longer start or message another agent, and no session can create a worktree without an agent, by typing the default program name.
- **Findings:** C-0696, C-0702 (FR-1, FR-2; it also creates the name table of FR-3).
- **Files:** `launch-level-guard.sh` (lines 10, 600, 645 and 650), `require-orca-worktree-agent.sh` (line 145, the header lines that state the rule, and the refusal text at lines 352-356), `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`, `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_require_orca_worktree_agent.py`, `tests/skills/test_issue_orca_worktree.py`, `docs/designs/sc-issue-launch-level-hook.md` (section 5.1, Escape), `docs/user-guide/freshness-hooks.md:54-55`, the version row in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, the two plugin copies, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:53`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:52`, and any test that pins those two template lines.
- **Extra files:**
  - `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: holds the guard version constant.
  - `tests/skills/test_issue_orca_worktree.py`: pins that constant.
  - `docs/designs/sc-issue-launch-level-hook.md`: states the guard's rule.
  - `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: has the version row.
  - `docs/user-guide/freshness-hooks.md`: lines 54-55 describe what the worktree hook blocks.
  - The plugin copies of `launch-level-guard.sh` and `require-orca-worktree-agent.sh`: the equality tests require them to match.
  - `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: workers are told which words a message may not hold.
  - Any test that pins those two template lines: it must move with them. Its name is not known yet and is written into the sub-issue text before it is changed.
- **What changes:**
  - The two fixed names are accepted at guard lines 600 and 645 and at line 145 of the worktree hook.
  - The allowed message pattern at `launch-level-guard.sh:645` holds the argument list in capture group 3 (the third bracketed part of the pattern), read at line 650. Accepting the second name adds a group, so line 650 reads the shifted group in the same commit.
  - The guard's version line goes from 6 to 7, in the script and in `GUARD_VERSION_LINE`.
  - The refusal text of the worktree hook names the program the caller used, or both names.
  - The sentence of forbidden words in the two worker instruction templates gains `orca-ide`.
  - The two changed scripts are copied unchanged over the plugin scripts of the same name.
- **Why the version line changes:** `superclaude install` without `--force` keeps an existing hook file (`src/superclaude/cli/install_hooks.py:288-290`), so an upgraded machine could keep the disarmed guard. The claim script (the script that takes an issue and starts a governed worker) refuses a governed launch when the installed guard lacks the expected version line (`orca_worktree.py:1170-1171`) and prints the reinstall command. The step from 5 to 6 was made for the same kind of change.
- **What becomes refused:** after D1 the guard treats every word whose base name is `orca-ide` as a call, as it does for `orca` today. A worker message whose text holds that word, `command -v orca-ide` and a shell search for the word become refused. This is the existing rule applied to the new name, and it only refuses more. The pull request lists the forms that become refused on a host where the program is `orca-ide`: a message with `--to`, a line break, a `$` in the quoted text, and verbs outside the allowed list.
- **Written limits:** a program name held in a variable or written with a wildcard is not seen (this is already so today), and only the two fixed names are known.
- **Failing-first tests:**
  - The existing lists of allowed and refused `orca` commands run a second time with the program name replaced by `orca-ide`, through one shared `ORCA_NAMES = ("orca", "orca-ide")`. The refused ones fail today. Run the second pass at one launch level, not four, to keep the suite fast.
  - A parity test: the same message body sent with `orca` and with `orca-ide` gets the same refusal.
  - A combined test: `orca-ide worktree create --agent claude --prompt x` passes the worktree hook alone and is refused by the launch guard for a governed worker, the same as the `orca` form.
  - The blocked cases of the worktree hook run with `orca-ide` and with `/usr/local/bin/orca-ide`.
- **Tests that must pass before and after:** the worker's own `send`, `ask` and `worker_done` forms with `orca-ide` stay allowed when the message text does not hold the word `orca-ide`. `cat notes/orca-ide.md` and `orca-idex status` are not treated as Orca.
- **Acceptance checks:** `uv run pytest tests/hooks tests/skills/test_issue_orca_worktree.py -q` passes. The plugin equality tests named under "Settled" pass. Undoing only the line 645 change makes the `orca-ide` message tests fail. Undoing only the line 650 change makes every allowed worker message test fail, for `orca` too.
- **Needs first:** nothing. **Parallel with:** D2, D5, D7, D8. D6 and D10 may also overlap it (see the note on `freshness-hooks.md` under "Order and parallelism"). **Estimate:** 5 hours.
- **Stop and ask:** none. The pull request must say that every machine needs `superclaude install --force` before its next governed launch.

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

- The two worker instruction templates (`worker-brief.txt` and `launch-prompt.md`) are beyond the extra files the coordinator has approved so far. They need the coordinator's yes before this sub-issue is built. Without them, workers are not told that a message may not hold the word `orca-ide`.
- A search of `src`, `tests`, `plugins` and `docs` for the phrase `ccsession, install_hooks` found only `worker-brief.txt:53`, so no test pins that phrase today. The other template line was not searched by its own wording; check again before the change.
- Design detail (design-spec.md section 2.1): guard line 600 becomes `orca | orca-ide)`, line 645 uses `orca(-ide)?`, and line 650 then reads `BASH_REMATCH[4]`.

## Regeneration 1: what the first plan got wrong

The first plan for this sub-issue (package `TASK-WF-plan01GuardNames-20261225-062252`) failed its review on 2026-12-25 with 4 blocking findings. This section is part of the source for the replacement plan. The review report is `.dev/reflect/pre-plan01GuardNames-20261225062703/REPORT.md`.

Facts settled since the text above was written:

- The coordinator's yes for the two worker templates has been given. Its words, in the task text for part 2 of issue 1775 that the coordinator sent to this worker on 2026-12-25: "YES, sub-issue 01 may also change worker-brief.txt and the launch-prompt.md template, for the one forbidden-word sentence each. It only adds a warning word and makes no guard refuse less. Keep the source and plugin copies of each in step where a test requires it." So both template files are approved extra files.
- In `launch-prompt.md` the sentence that tells a worker which words a completion message may not hold is at line 93 ("Plain words only; no tool or command names and no word that ends in .claude or .claude/ in the subject or body."), not at line 52. Line 52 is about the words close, fix and resolve. Line 93 is the one sentence that changes in that file.
- Neither template has a plugin copy (a search of `plugins/` and `src/` for the two file names finds only the two source files). A search of `src`, `tests`, `plugins`, `docs` and `scripts` for the words "no tool or command names" finds only `launch-prompt.md:93`, so no test pins that wording today.
- This checkout holds generated copies of the hook scripts under its project settings folder (`.claude/hooks/`), among them `launch-level-guard.sh` and `require-orca-worktree-agent.sh`. `make sync-dev` overwrites them. The standing rule says an installed hook under a project's settings folder is never edited or reinstalled. Running `make sync-dev` therefore needs the coordinator's yes, asked with the plan approval.

Blocking findings the replacement plan must fix:

- M1: the plan recorded no coordinator's yes and had no stop before work started, and it left `launch-prompt.md` unchanged without a ruling. Fix: state the yes above, change the one sentence in each template, and search the tests for each sentence before changing it.
- M2: the second pass with `orca-ide` left out the main lists `ESCAPE_BASH` (refused, `tests/hooks/test_launch_level_guard.py:3267`) and `NONE_BASH` (allowed, `tests/hooks/test_launch_level_guard.py:3306`) and the read-only allowed list of `tests/hooks/test_launch_level_guard_worker.py` (lines 315 to 332), and it replaced only a leading program word, which misses rows where the program is not the first word. Fix: run all these lists a second time, at one launch level, with rows built by one helper that rewrites every separate word `orca` to `orca-ide`.
- M3: the combined two-guard test, the new stale case for an installed version 6, the version 7 expectations and the new refused rows were first run after their fixes. Fix: write every new or changed test expectation before any script change, run all touched test files once, and save that failing output.
- M4: `make sync-dev` and `make verify-sync` were missing. Fix: run them after the last change to a file under `src/superclaude/`, only with the coordinator's yes (see above), and stop and ask when either fails for a reason outside this sub-issue's files.

Medium findings the replacement plan must not repeat:

- M5: nothing carried the required pull request contents (the forms that become refused, the forced reinstall notice, one outcome per finding number, tests with before and after results, every changed verdict, the "Refs" line). A governed worker passes that text through a file.
- M6: `docs/testing/release/a6-baseline.md` lines 18 to 21 pin guard lines 72, 77, 84 and 696 by number, checked by `tests/skills/test_release_testing_baselines.py`. An edit in the guard above line 696 must add and remove no lines.
- M7: the refusal text of the worktree hook names the program on lines 352, 353 and 356. All three must name both programs, and `BLOCK_MESSAGE` in `tests/hooks/test_require_orca_worktree_agent.py` (lines 31 to 37, compared exactly) changes with them.
- M8: `tests/ci_support/trials/S-04.txt:4373` lists the test `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` by name. The test keeps its name; only what it asserts changes.

Notes, for the record only (not to be built):

- M9: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 1696 to 1698 will still say the second name is unseen, and both worker templates show the completion call with the first program name only. Both go to the coordinator as remarks.
- M11: the full test run before the commit must be named: `make test`, with its output saved.

## Revision 1

- Replaces package: TASK-WF-plan01GuardNames-20261225-071659 (archived under .dev/tasks/archive/TASK-WF-plan01GuardNames-20261225-071659/)
- Review report: .dev/reflect/pre-plan01GuardNames-20261225072146/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan01GuardNames-20261225-082253 (archived under .dev/tasks/archive/TASK-WF-plan01GuardNames-20261225-082253/)
- Review report: .dev/tasks/archive/TASK-WF-plan01GuardNames-20261225-082253/artifacts/re-review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
