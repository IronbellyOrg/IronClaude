# Issue 1775, parts 01 (remainder) and 02: the second program name `orca-ide`

## In plain words

Background: The Orca program is installed as `orca` on some machines and as `orca-ide` on others. Part 02 makes the worker stop guard (a hook that checks for an open task when a worker tries to stop) try both names. Part 01 taught two other guards the second name; four small pieces of it are still missing. The coordinator ordered on 2026-12-26 that both go into one plan and one pull request.

What each answer does: No answer needed. This is the source text of a plan.

Risks: The stop guard refuses at most two stops per dispatch (one assignment of a task to a worker), and both names share that limit. See the section "Shared limit of two blocks".

## Part 02: the stop guard finds Orca under either name

Parent: issue 1775 (the audit follow-up on the hook scripts). Deliverable D2 of `.dev/issues/1775/design-spec.md`. Finding C-0867 (FR-3). The part text is `.dev/issues/1775/sub-issues/02-stop-guard-name.md`.

- **Delivers:** the worker stop guard `src/superclaude/hooks/scripts/worker-stop-guard.sh` finds Orca under either name. It refuses a stop only in enforce mode; its default mode only logs.
- **Files:** `src/superclaude/hooks/scripts/worker-stop-guard.sh` (lines 10, 177, 203 and 303-304), `tests/hooks/test_worker_stop_guard.py` (line 104), `tests/hooks/test_worker_stop_guard_identity.py`.
- **Order of the two names (coordinator decision of 19:33 UTC 2026-12-26, after a Decide run; not an owner ruling):** `orca` first. Today's call to `orca` stays first and unchanged; `orca-ide` is tried second, and only when `orca` is absent or did not show an open task for this terminal, inside the same 4 second deadline. The part text (line 20, "Try `orca-ide` first", and line 31) says the other order. That order is not allowed: by the time limits of the script (lines 165 to 198: deadline 4000 ms, each call the smaller of 2500 ms and the remaining time minus 500 ms, no call under 1000 ms) an `orca-ide` that hangs leaves `orca` about 900 ms, so a stop refused today would be allowed, and only the owner's own words can accept a guard that refuses less.
- **The departure is said plainly:** the plan carries one sentence, and the pull request text carries one sentence, that the order is `orca` first, why, and the known limit: where `orca` is another program that hangs, `orca-ide` gets about 1 second, so a slow `orca-ide` ends as unknown and the stop is allowed; such a machine has no working guard today. The script carries a comment that starts with `shortcut:` and states that limit.
- **What changes:**
  - The call (line 177) takes the program name from a variable. The time arithmetic of lines 167 to 173 is not changed.
  - The program-present check (line 203) accepts either name; `tool_missing` only when neither is found (or `timeout` or `head` is missing).
  - The page loop (lines 207 to 237, at most three pages) runs for `orca` first when it is on the path. When that try ends without an open task for this terminal, or `orca` is absent, and `orca-ide` is on the path, the same loop runs for `orca-ide` with a fresh cursor and page count, under the same deadline.
  - The log row keeps the reason and exit code of `orca` (the first program) unless `orca-ide` finds an open task.
  - The logged "on path" field (lines 303-304) is `yes` when either name is found.
  - The line `worker-stop-guard-version` (line 10, now 3) becomes 4, together with the test that pins it (`tests/hooks/test_worker_stop_guard.py:104`). The header comment must not put any word other than `worker-list` after the words `orca orchestration` (`tests/hooks/test_worker_stop_guard.py:108-123` checks that).
- **Tests the plan must hold, each written and seen to fail first where it tests new behaviour** (fake programs on a closed path that holds only links and fakes, a temporary home folder, made-up input):
  - (a) The hang case: `orca-ide` hangs, `orca` answers with an open task after a delay between 1 and 2.5 seconds: the stop still blocks in enforce mode.
  - (b) `orca` missing, or present without an open task (exits non-zero, prints text that is not JSON, has no row, has a closed row, answers three pages slowly at about 0.3 seconds each so that at least two seconds remain, or ends at once with status 124), and `orca-ide` shows an open task: the stop blocks. In the slow case the third page of `orca` says there is more and carries a marker, and the test checks that `orca` received three calls and `orca-ide` exactly the first-page arguments.
  - (c) Every case refused today is still refused: the existing stop guard tests stay unchanged and green (`tests/hooks/test_worker_stop_guard.py` apart from line 104, `tests/hooks/test_worker_stop_guard_block.py`, `tests/hooks/test_worker_stop_guard_cap.py`, and every existing test of `tests/hooks/test_worker_stop_guard_identity.py`).
  - With only `orca` present, the guard makes the same calls and writes the same rows as today, compared with a run where `orca-ide` is also present and answers with no row (an open row on page one, an open row on page two, a closed row; `orca-ide` receives no call in the open cases and one call in the closed case).
  - `orca` shows an open task and `orca-ide` in turn sleeps 30 seconds, ignores the stop signal, exits 3, prints text that is not JSON, or is absent: every case blocks inside five seconds.
  - The written limit: `orca` sleeps 30 seconds and `orca-ide` would show an open task: the run ends inside five seconds; either outcome is accepted, but when the stop is allowed the row holds the first program's result (`orca_timeout`, 124), and with only that sleeping `orca` the stop is allowed too.
  - Both sleep: allowed inside five seconds with `orca_timeout`. Only `orca-ide`, exit 3: allowed with `orca_exit_nonzero` and 3. Neither shows a task (`orca` exits 3, `orca-ide` has no row): allowed, the row keeps `orca_exit_nonzero` and 3. Only `orca-ide`, log mode: `would_block` true, nothing printed. The on-path field is `no` with neither name and `yes` with only `orca-ide`; this test is written with the failing-first tests.
  - In the case where `orca` ends at once with status 124, the row carries the result of `orca-ide`; the test asserts no timeout value there.
- **Evidence commands:** each `superclaude evidence capture` command is run from the repository root and its `--out` value is the path, from the root, of the file inside the `artifacts` folder of the plan's package (the tool resolves `--out` against the folder it is run from, `src/superclaude/cli/evidence/cli.py:245`); `--kind`, `--out` and `--owner` are all required (`cli.py:299-301`), and `--owner` names the plan's own package folder. The plan may not spell a path under the to-do folder, so it describes that path in words.
- **Acceptance checks:** the named test files pass, no existing expected verdict changes apart from the sequence in the next section, and the deliverable checks again that this script has no plugin copy (no file matching `plugins/superclaude/hooks/scripts/*stop-guard*`).

## Shared limit of two blocks

`src/superclaude/hooks/scripts/worker-stop-guard.sh` lines 246 to 281: a block is at most twice per dispatch; slot n is a folder named by the dispatch id; when both slots exist the stop is allowed with the reason `cap_reached`. Both program names report the same dispatch id, so a block that `orca-ide` causes uses up a slot.

- Three fresh stops in enforce mode, both names present: on stops one and two `orca` exits 3 and `orca-ide` shows the open task; on stop three `orca` shows the open task. Today: allowed, allowed, blocked. After the change: blocked, blocked, allowed (`would_block` false, `cap_reached`, 2 blocks). The number of blocks for a dispatch never drops; one later stop changes from refused to allowed.
- The plan pins this sequence with a test that is written and seen to fail before the script changes, and with its counterpart with only `orca` on the path.
- The safety statement of the plan is therefore worded for a single stop: no single stop, with the same count of earlier blocks for its dispatch, that is refused today becomes allowed.
- This point was put to the coordinator in the plan approval request of 20:28 UTC 2026-12-26 (file `.dev/issues/1775/worker-spec/handoff/30-plan-02.md`); the reply so far is the automatic "Decide it yourself", which is not an approval. The plan therefore says: no change to `worker-stop-guard.sh` starts before the coordinator's word on the shared limit. The tasks of the part 01 remainder do not depend on that word.

## Part 01 remainder: four places that still name only `orca`

Read at commit a419ac2aaa (file `.dev/issues/1775/worker-spec/handoff/28-part01-remainder.md`). One task of its own in the plan.

1. `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` line 53: the list of words a message may not hold is "orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline". `orca-ide` is added to it.
2. `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: the header lines 30 and 35 to 37 state the rule for `orca` only, and the refusal text at lines 352 to 356 names only `orca worktree create`. Both name the two program names (or the name the caller used). No condition of the hook changes: it refuses exactly the same calls as before; only comment and message text change. The plugin copy `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` is replaced by a byte copy of the changed script.
3. `docs/user-guide/freshness-hooks.md` lines 54 and 55 say the hook blocks `orca worktree create` with no second name (line 64 has it). They name both.
4. `docs/designs/sc-issue-launch-level-hook.md` section 5.1, rule Escape: `orca-ide` appears in this document only on line 36. Section 5.1 names it where it names the program word.

- **Extra files of this part:** the five files above, and the test files that pin their text: `tests/hooks/test_require_orca_worktree_agent.py`, and any test found to hold the changed sentences (a search of `src`, `plugins` and `tests` for "none of the words" found no test that holds the sentence of item 1).
- **Tests:** a test of new text is written and seen to fail first: the refusal text names `orca-ide`; the worker brief template line holds `orca-ide`. The existing tests of the worktree hook stay green, and no refusal verdict of that hook changes. The test that the plugin copy equals the source script stays green.
- The launch prompt template `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` has no sentence of forbidden message words; nothing is added there.
- If the worktree hook has a version line that a test or a document pins, the plan says whether a text-only change raises it, from what the files say.

## Rules that apply

- No change may make a guard refuse less. If one seems needed, stop and ask.
- Each test of new behaviour is run and seen to fail before the fix.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No test is deleted, loosened or skipped to let a change through.
- Only the files named in this text change.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged. No installed primitive gains a `src/superclaude/` path.
- `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit. While building only the named test files run; the full run happens once, before the commit, and only after asking the coordinator. No commit, push or pull request is part of the plan.
- The pull request notes list one outcome per finding number, the tests run with before and after results, every verdict that changed (the three-stop sequence in both directions), the order sentence with the known limit, that the stop guard has no plugin copy and its version line went from 3 to 4, and that a machine gets the new scripts only when its hooks are installed again, which is a person's step. The body carries the line `Refs IronbellyOrg/IronClaude#1775 (parts 01 and 02)` and no closing word with the issue number. Follow-up candidates are listed; no issue is created.

## Earlier plan of part 02

A plan for part 02 alone was written and reviewed before the coordinator's decision arrived (package TASK-WF-plan02StopGuardN-20261226-202000, final review PASS). This text carries its reviewed content and the review corrections (evidence paths, the 0.3 second delay, what `orca-ide` answers in the comparisons, the first-page arguments check, the single-stop wording, the three-stop test written first, the on-path test written first, no timeout value in the status 124 case). The new plan replaces that package.
