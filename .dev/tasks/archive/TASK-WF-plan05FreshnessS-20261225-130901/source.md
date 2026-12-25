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
