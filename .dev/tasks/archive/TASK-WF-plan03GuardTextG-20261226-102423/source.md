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
