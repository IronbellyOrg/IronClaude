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
