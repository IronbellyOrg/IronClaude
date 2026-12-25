# Sub-issue 05 of issue 1775: The freshness hooks report correct facts and keep their state safe

## In plain words

Background: The freshness hooks (hooks that remind the model to read files again and that check an edit follows a read) report some wrong facts, and a hostile session id or two hooks writing at once can damage their state files. This sub-issue repairs five such faults.

What each answer does: No answer needed.

Risks: For one odd session id (`../../x`) an edit that is allowed today becomes refused. That is more refusal, never less.

## Issue text

Parent: issue 1775 (the audit follow-up on the hook scripts). Deliverable D5 of `.dev/issues/1775/design-spec.md`. Hook paths are under `src/superclaude/hooks/scripts/` unless a full path is shown.

- **Delivers:** a per-turn context note that is true, and state files that hostile or concurrent input cannot damage.
- **Findings:** C-0698, C-0752, C-0751, C-0869, C-0750 (FR-7 to FR-11).
- **Files:** `freshness-user-prompt.sh`, `freshness-session-start.sh`, `freshness-pre-edit.sh`, `freshness-post-read.sh`, `freshness-subagent-stop.sh`, `auggie-flag-clear.sh`, a new `tests/hooks/test_freshness_state.py`, and `docs/testing/release/plugin-drift.md`. That document lists plugin files that already differ from source. The last two scripts are equal today, so each needs one new line there, and no plugin file changes.
- **Extra files:**
  - `docs/testing/release/plugin-drift.md`: records that two more scripts now differ from their plugin copies.
- **What changes:**
  - The server test accepts `auggie` or `litellm`. The "project not indexed" warning names both search tools, so that it names the one the host has.
  - The count pattern becomes `^(.M|M.) `.
  - The memory index shows the `description:` value of the header (the block at the top of a memory file) when there is one, else the first non-blank line after the header. A description that spans lines shows its first text line.
  - A session id is "unsafe" when it is empty or holds any character outside `[A-Za-z0-9._-]`, the check that `freshness-subagent-start.sh:16-18` already has. A missing id stays `unknown`, as today.
  - For an unsafe id, the counters (turns, last prompt time, background agents, tool calls) use the file name `unknown`; the read recorder (`freshness-post-read.sh`) exits before any write; the reminder block (`freshness-session-start.sh:132-140`, `freshness-user-prompt.sh:134-192`) is skipped; the deleting script (`auggie-flag-clear.sh`) exits before line 24; and the edit gate (the check before an edit) still compares the raw id.
  - The trim (the step that shortens `reads.jsonl`) takes `reads.jsonl.lock` before it creates its temporary file, never rewrites when it cannot get the lock, and leaves no temporary file behind. The writer releases its per-session counter lock, waits at most half a second for the shared lock, then appends in any case. On a host without `flock` (the system tool that locks a file) both behave as today.
- **Why an unsafe id gets no shared safe name for reads:** for an id such as `a/b`, today's recorder writes nothing and the later edit is refused. A shared safe name would record the read and allow the edit, which is a guard refusing less.
- **One behaviour change to state openly:** with the id `../../x`, today the read is recorded and the edit allowed. After the fix the edit is refused, which is more refusal.
- **What the lock promises:** a trim never removes a line written under the lock. It does not promise that no record is ever lost. A lost line only causes one more refusal and one more Read.
- **Written limits:** the `litellm` entry in the settings proves that the gateway is registered, not that code search works. A registration in a project file is not read.
- **Failing-first tests:**
  - With only `litellm` registered and the project listed, the reminder line appears, and a resumed session creates its pending file.
  - A repository with an untracked file `a M b` and an added file `x M y`, and nothing modified, reports `0M`.
  - A memory file with a header never yields `---`.
  - For the ids `a/b` and `../../x`, a Read followed by an Edit of an existing file is refused, and marker files placed outside the state folder keep their bytes, for each script in the file list.
  - A forced overlap of a trim and an append, using a process barrier (both processes wait for each other at a set point, so sleeps are not the proof) and two sessions. Also a lock timeout, and the branch without `flock`. No existing test runs the recorder or the trim, so these tests are their only protection.
- **Tests that must pass before and after:** for `a.b`, a normal id and a missing id, the verdicts are the same as before.
- **Acceptance checks:** the tests above pass, and with neither server registered no reminder appears.
- **Needs first:** nothing. **Parallel with:** D1, D2, D3, D4, D7, D8, D9, D10, D11. **Estimate:** 5 hours.
- **Stop and ask:** none.

## Rules that apply to this sub-issue

- No change may make a guard refuse less. If one seems needed, stop and ask.
- Each test of new behaviour is run and seen to fail before the fix.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No test is deleted, loosened or skipped to let a change through.
- Only the files named above change. A further file needs a new line under "Extra files" first.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged.
- `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit.
- The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. Its body names this sub-issue on one line with "Refs".

## Regeneration 1: what the first plan got wrong

The first plan for this sub-issue (package `TASK-WF-plan05FreshnessS-20261225-130901`) failed its review on 2026-12-25 with 5 blocking findings. This section is part of the source for the replacement plan. The review report is `.dev/reflect/pre-plan05FreshnessS-20261225131341/REPORT.md`. Script paths below are under `src/superclaude/hooks/scripts/`.

Facts settled by the review, read from the scripts at base commit 62c0bbaafe507704664a9378c9dea32a19ac94ea (nothing was run):

- The long "project not indexed" warning (`freshness-user-prompt.sh:182`) holds the project path twice (once inside the dismiss file name) and the home folder path twice. Line 183 swaps it for a short text (line 184) when it is longer than 300 characters (line 12), and the short text names no tool. Once the second tool name (46 characters) is added, the long text survives only when the home and project paths together are about 40 characters or fewer. The warning is shown once per project (lines 179 to 181).
- The verdict change is wider than the one id `../../x`. Today a Read is recorded, and the later Edit allowed, for any id for which the recorder can write: ids with a space or a colon (`a b`, `a:b`), the empty id (`jq -r '.session_id // "unknown"'` keeps an empty string, `freshness-post-read.sh:12`), and `../../x`. On a host without `flock` the id `a/b` is recorded too (`freshness-post-read.sh:33-36` are skipped). After the change none of these reads is recorded and the Edit is refused. That is more refusal for every such id.
- The model check at `freshness-subagent-start.sh:16-18` overwrites the id variable with `unknown`. Pasted unchanged it is right in four of the six scripts and wrong in two: in the edit check (`freshness-pre-edit.sh`, one variable serves the counter at line 39 and the lookup at lines 64 to 71) it would let an unsafe id match reads stored under `unknown`; in the recorder (`freshness-post-read.sh`) it would store an unsafe id's read under `unknown` in place of exiting. Both wrong builds refuse less than today.
- Three scripts create the `logs` folder beside the state folder (`freshness-pre-edit.sh:10`, `freshness-user-prompt.sh:13-15`, `freshness-session-start.sh:17-18`), and the edit check writes one row per decision to `logs/freshness-hook.jsonl` (`freshness-pre-edit.sh:112-120`).
- Marker files for the id `../../x`: the counter path `state/<folder>/../../x.txt` is the file `x.txt` in the `.claude` folder of the home. Today `freshness-user-prompt.sh` (turn counter, line 43), `freshness-pre-edit.sh` (line 51), `freshness-post-read.sh` (line 41) and `freshness-subagent-stop.sh` (lines 24 to 26) overwrite it in a fresh home. `auggie-flag-clear.sh` deletes it (lines 24 to 26) only when the folder `state/auggie-first-pending` exists, which that script does not create. `freshness-session-start.sh` does not overwrite an existing file when seeding (lines 19 to 22) and truncates it only at line 140, on the resume path with `auggie` registered.
- Today's trim takes the lock at `freshness-session-start.sh:40-43`, reads at lines 44 to 46 and replaces the file at line 47, in the background (line 53). Today's recorder never waits for `reads.jsonl.lock`. The lock file's own name matches the pattern `reads.jsonl.*`.
- `src/superclaude/hooks/hooks.json:173-174` registers the recorder with a limit of one second, not waited for.
- The checker's notes on wording: plan rule "no test is loosened; stop and ask if a Task 1 test is wrong" does not forbid every later change to a test, it orders a stop; `tests/skills/test_mcp_proxy_names.py` reads the plugin copies of the hook scripts, not the source scripts this plan changes.

Blocking findings the replacement plan must fix:

- M1: the short warning text and the 300-character limit were left unchanged, so the warning named no search tool on most machines, and the only test used short paths. Fix: the short text also names both tools and keeps the dismiss file path; the limit only decides which of the two texts is shown; one test case with long paths (asserting both names and the words "dismiss state") and one with short paths (home plus project of 30 characters or fewer, asserting both names and the words "re-arm warning"); each case states what makes the warning appear (a pending file or an elapsed time over the threshold), uses a fresh home, and runs without the environment variables `AUGGIE_FIRST_DISABLE` and `AUGGIE_FIRST_THRESHOLD`.
- M2: the plan said "No other verdict changes". Fix: state the whole class from the facts above in the constraints and in the pull request handoff, say "on a host with `flock`" where the plan describes today's behaviour for `a/b`, and add the ids `a b` and the empty id to the read-then-edit test.
- M3: no test failed if the edit check compared a replaced id. Fix: a test in the "must pass before and after" group: after a recorder run for an existing file with no session id, an Edit of that file with each of the ids `a/b`, `../../x`, `a b` and the empty id exits 2. The task text says the edit check keeps the raw id for its lookup and only the counter file name uses `unknown`.
- M4: no test failed if the recorder stored an unsafe id's read under `unknown`. Fix: a second test in that group: after a recorder run for an existing file with each of those four ids, an Edit of that file with no session id exits 2, and `reads.jsonl` holds no record whose `session_id` is `unknown`.
- M5: the check "no new file appears outside the state folder" could not pass on correct code. Fix: "inside the temporary home, no new file appears outside the state folder and the `logs` folder".

Medium findings the replacement plan must not repeat:

- M6: both unsafe test ids held `/`, one marker case served all scripts, and two marker cases passed on today's code. One marker case per script with the set-up from the facts above (`auggie-flag-clear.sh`: create `state/auggie-first-pending` first; `freshness-session-start.sh`: `source: resume` with `auggie` registered); the failing-run list names each script's marker case; an id without `/` (`a b`) is among the unsafe ids.
- M7: the overlap and timeout tests named no hold point, no release rule and no end signal. Hold the trim after it has read `reads.jsonl` and before it replaces it (a stand-in for the trim's `mv`); release it when the recorder has reached its wait for `reads.jsonl.lock` or has exited, whichever comes first; know the trim has ended from its standard output closing; the leftover-file check says "other than `reads.jsonl.lock`"; the plan says that on the repaired code the overlap result depends on the trim finishing within the recorder's half-second wait.
- M8: the half-second wait sits inside the one-second hook limit. The recorder's whole run with the lock held is measured in the timeout test and recorded.
- M9: the rule for a further file dropped the second half of the source rule: the file is also written into the sub-issue text under "Extra files" before it is changed.
- M10: `docs/testing/release/G15-freshness-hooks.md` line 195 holds the old one-tool warning word for word and line 285 skips its live step unless `auggie` is registered. The file is outside the file list; the plan does not edit it and records it as a follow-up for the coordinator in the pull request handoff.

Notes, for the record only:

- M11: the first plan said "the four places" for five line locations.
- M12: the first plan gave a wrong reason for `tests/skills/test_mcp_proxy_names.py` passing, and was loose on three shapes of memory file (a file that is only a header, a header that never closes, a body whose first non-blank line is `---`).

## Revision 1

- Replaces package: TASK-WF-plan05FreshnessS-20261225-140314 (archived under .dev/tasks/archive/TASK-WF-plan05FreshnessS-20261225-140314/)
- Review report: .dev/reflect/pre-plan05FreshnessS-20261225140741/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan05FreshnessS-20261225-144558 (archived under .dev/tasks/archive/TASK-WF-plan05FreshnessS-20261225-144558/)
- Review report: .dev/reflect/rereview-plan05FreshnessS-20261225-3/re-review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
