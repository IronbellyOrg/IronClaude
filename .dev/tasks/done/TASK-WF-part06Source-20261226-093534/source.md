# Issue 1765, part 06: source for the plan

This file is the planning source for part 06 of issue 1765. It has two sections: the part text (the work order, unchanged) and a reading of that text against the code at commit 14e7011bc (the development branch after part 05 was merged). Where the two disagree on a line number, the reading of today's code wins; where they disagree on behaviour, the part text wins and the difference is named.

## In plain words

Background: part 06 fixes three small faults of the swarm command line outside its main run path: job commands that can hit another job, a merged report that can hold an old review, and a readiness script that says "ready" when the command would refuse.
What each answer does: No answer needed. This is the source of a plan.
Risks: the line numbers in the part text were written on 2026-12-25 and five parts have been merged since; the section "Today's code" gives the current ones.

## Section 1: the part text (unchanged)

The text is the local copy `.dev/issues/1765/sub-issues/06-small-faults-outside-run-path.md`, equal to the comment https://github.com/IronbellyOrg/IronClaude/issues/1765#issuecomment-8076141618 below its header (compared on 2026-12-26; only the header added when the sub-issue was folded into the parent differs). The full design is `.dev/issues/1765/design-spec.md`, part B, section "D6" (lines 399 to 461).

(Headings are moved two levels down so they sit inside this section; the words are unchanged.)

#### Swarm: job commands hit only their own job, honest merged report, honest readiness check

Parent: issue 1765 (swarm command line faults). Findings: C-0470, C-0638, C-0468, C-1152. Size: at most 3.5 hours for all three parts (a ceiling from the parent's effort table, not measured). Grade: medium and low.

#### In plain words (of the part)

Background: three small faults outside the main run path. (1) Background jobs run in tmux sessions named `swarm-<job>`. tmux matches names by their start, so a command for job `job1` can attach to or kill job `job10`; and `swarm kill` refuses to work when typed inside tmux, although killing does not need to nest sessions. (2) In a reused output folder, the merged report (`merged.md`) can contain an old review file of a reviewer that failed in this run. (3) The readiness script `scripts/swarm_env_readiness.sh` counts model slots by its own rule and says "ready" in cases where the command itself would refuse to start.

What each answer does: No answer needed. This is a work item.

Risks: `swarm kill` typed inside the job's own tmux session can end itself before it writes the final state (a known limit, stated in the help text). A reviewer whose answer could not be read no longer appears in the merged report, although its own file stays. Attaching with the exact name form is not proven by a test and needs one check by hand.

#### What it delivers

Three separate parts, each with its own checks and tests. One passing part does not stand in for the others.

**Job control (C-0470, C-0638).** A private helper `_exact_target(job_id)` in `src/superclaude/cli/swarm/tmux.py` returns `=swarm-<job>`, the form tmux reads as an exact name. It is used for the lookup, attach and kill calls (lines 130, 195, 213). New sessions keep the plain name. In `kill_cmd` (`src/superclaude/cli/swarm/commands.py:4087-4094`) the "tmux available" check is deleted; a missing tmux is still reported with exit 2. Launch and attach keep the check.

**Merged report (C-0468).** In `_reducer_normalize_merge` (`src/superclaude/cli/swarm/reduce.py:247`), the merge gets a copy of each reviewer that did not succeed with an empty file path. The heading of that reviewer stays, with no text. The result file still holds the original path. `merge.py` is not changed, and no old file is deleted.

**Readiness script (C-1152).** The script's own reading of the variables (lines 103-148) is replaced by one call to the command's own check, `read_env()`. If the check cannot be loaded, the script fails and says so. Its output says that "ready" covers the default variable names and the environment's model slots only.

Full design: `.dev/issues/1765/design-spec.md`, part A.2 rows D6 and part B section D6.

#### Acceptance checks

- Job control: with only `swarm-job10` alive, a lookup for `job1` finds nothing and a kill for `job1` kills nothing. With both alive, killing `job1` leaves only `swarm-job10`. `swarm kill` works with the `TMUX` variable set; `swarm attach` still exits 2 there.
- Merged report: after a run in a reused folder where one reviewer times out, `merged.md` has that reviewer's heading and none of the old text; the result file still holds the original path.
- Readiness script: with only skipped models set, blank credentials, or slots holding only white space, it exits 1 and does not print "environment ready". Its verdict equals that of `read_env()` for the same environment. It never prints the key.

#### Failing-first tests

Tests live in `tests/swarm/`. No swarm run and no model call.

| Part | Test file | What it asserts |
|---|---|---|
| Job control | `test_kill_cmd.py` | With `TMUX` set and the kill function patched, `swarm kill` exits 0 and calls it. With recorded subprocess calls, every `-t` value of lookup and kill starts with `=swarm-`. |
| Job control | `test_kill_cmd.py` | With real tmux on a private socket folder (skipped if tmux is missing): start `job1` and `job10` running `sleep`, kill `job1`, only `job10` remains. |
| Job control | `test_attach_cmd.py` | The `-t` value of attach starts with `=swarm-`. Attach inside tmux is still refused (passes today). |
| Merged report | `test_reduce.py` | Two successful reviewers and one timed-out reviewer whose file path holds old text: three headings, old text absent, original path still in the result file. |
| Readiness | `test_t2_env_contract.py` | The script, run with a clean environment and a stand-in `uv` that starts the test's own Python: skipped-only, blank credentials and white-space slots fail; sparse slots count only usable ones; enough models pass; the key never appears. |

Test that pins the old behaviour and must change: `test_kill_cmd.py:104` patches the deleted check; it must make tmux missing instead and expect the "tmux is not installed" message.

#### Gate

`uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` (the reflect command uses the same merge step) and `make lint` pass before the single commit.

#### Document lines to correct

`docs/swarm/command-reference.md:248-249, 267`; `docs/swarm/operator-runbook.md:254-255`; `docs/swarm/env-readiness.md:155-156`. Check each line before editing; the list comes from reading.

#### What it needs first

Nothing.

#### Parallel work

It may run beside any other deliverable. It shares `commands.py` with 01 to 05, but only the `kill_cmd` block, which none of them edits; its test files are edited by no other deliverable. Whichever merges second updates from `integration` first. With one agent working one at a time, it goes last.

## Section 2: today's code (commit 14e7011bc), read on 2026-12-26

### Job control

- `src/superclaude/cli/swarm/tmux.py`: `session_name` is at lines 108 to 121. The three `-t` arguments are still at line 130 (`has_session`, through the local `target` set on line 128), line 195 (`attach`) and line 213 (`kill`). `launch_detached` (line 169) names the new session with `-s` and must keep the plain name. There is no `_exact_target` yet.
- `src/superclaude/cli/swarm/commands.py`: the check to delete in `kill_cmd` is now at lines 4488 to 4495 (the part text says 4087 to 4094). `kill_cmd` starts at line 4454. Its docstring (lines 4469 to 4472), the comment block above the command (around line 4345, "tmux not installed / nested tmux session") and the comment on line 4500 ("Race: tmux disappeared between is_tmux_available() and kill()") name the deleted check and change with it. `tmux.kill` raises `TmuxUnavailableError("tmux is not installed; cannot kill swarm session")` (tmux.py line 209) and `kill_cmd` already turns it into exit 2 (lines 4499 to 4502).
- `attach_cmd` (line 4248) keeps its check at line 4280. `_launch_detached_run` keeps its check at line 1469.
- The help text of `swarm kill` must state the known limit: typed inside the job's own tmux session it can end itself before it writes the final state.
- `tests/swarm/test_kill_cmd.py`: the test that pins the old behaviour is `test_kill_tmux_unavailable_exits_usage` at lines 104 to 110; it patches `is_tmux_available` and expects "tmux is not available". Other tests of the file patch `is_tmux_available` to True (lines 121, 139, 155, 305); after the change that patch has no effect there and may stay or go. `tests/swarm/test_attach_cmd.py` line 93 expects "tmux is not available" for attach and stays valid.

### Merged report

- `src/superclaude/cli/swarm/reduce.py`: `_reducer_normalize_merge` is still at line 247; its last line (265) hands `list(worker_results)` to the merge function. The result file is built from the original list (`output_files=list(worker_results)`, line 709).
- `tests/cli/reflect` uses the same merge step and is part of the gate.

### Readiness script

- `scripts/swarm_env_readiness.sh` is 163 lines. Its own reading of the variables is still lines 103 to 148; the summary and the "environment ready for swarm run." line are lines 150 to 163. `check_dep` (lines 76 to 90) shows how the script starts Python: `uv run python` first, then the plain interpreter.
- `read_env()` is now at `src/superclaude/cli/swarm/transports/openai_compat.py` line 274 (the design says 240). It calls `read_env_for_pool` (line 206), which strips values, drops empty slots and drops skipped models (`without_skipped_models`, line 201), and raises `TransportEnvError` (line 152) with the missing names.
- `tests/swarm/test_t2_env_contract.py` exists and today tests `read_env` only; no test runs the script.

### Document lines

- `docs/swarm/command-reference.md`: the kill exit line is now lines 251 to 252 ("tmux missing, nested tmux, ..."), not 248 to 249. Line 267 is now the `manifest.json` row of the artifact table; the row the part text most likely meant is the `merged.md` row, now line 270 ("Wave 3 merge of the worker outputs"). The plan must check that row against the new merged report behaviour and state what it found.
- `docs/swarm/operator-runbook.md`: lines 254 to 255 still hold "tmux missing, nested tmux" for kill.
- `docs/swarm/env-readiness.md`: lines 155 to 156 still say the script "mirrors this contract".
- Only lines that this part's code change makes wrong are corrected.

### Standing limits for this part (from the coordinator)

- Practice and mock transports only: no paid or real swarm run and no model call. The job-control test with a real tmux server uses a private socket folder, starts only `sleep`, and is skipped when tmux is missing.
- One commit, one pull request, text "Refs IronbellyOrg/IronClaude#1765 (part 06)", never a closing word. No GitHub issue is created.
- Gate before the commit: `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev` and `make verify-sync`, and one full test run, all with the proxy key variable unset.
- New test ids that two CI lanes collect get their keep rows in `tests/ci_support/ledger.yaml` in the first commit.
- The pull request text names: attach with the exact name form is not proven by a test and needs one check by hand; a `parse_error` reviewer's text leaves `merged.md` but stays in its own file; old files are not deleted and `merge.py` is not changed.

## Revision 1

- Replaces package: TASK-WF-part06Source-20261226-084437 (archived under .dev/tasks/archive/TASK-WF-part06Source-20261226-084437/)
- Review report: .dev/reflect/pre-TASK-WF-part06Source-20261226085723/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part06Source-20261226-093121 (archived under .dev/tasks/archive/TASK-WF-part06Source-20261226-093121/)
- Review report: .dev/reflect/rereview-TASK-WF-part06Source-20261226-0935/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
