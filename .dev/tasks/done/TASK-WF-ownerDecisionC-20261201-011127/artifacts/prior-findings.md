review: 3 of 3

## Verdict

FAIL, because of N1. All three earlier blockers (MG-01, MG-02, MG-03) are fixed. The fix for MG-01 created a new blocking problem: the executor is now asked to pass a check that depends on a checksum reading taken only after it reports done.

## Evidence block

Source: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-213517/artifacts/rereview-1/diff-w.txt (44 lines, 11 changed hunks, read in full).

BEFORE (baseline)
```
< slug: TASK-WF-ownerDecisionC-20261130-211000
< - The file written into a worktree is `.claude/settings.local.json`. `.gitignore` line 127 (`.claude/*`, with `!.claude/settings.json` on line 128) ignores it; `git check-ignore -v .claude/settings.local.json` printed that rule when the first version of this plan was written. It must never be staged. The only `.claude/` path that may ever be staged is `.claude/settings.json`; `make sync-dev` output under `.claude/` stays unstaged, and `make verify-sync` must pass before the end.
< - Function `prepare_worker_settings(wt: str) -> tuple[str, str]` returns `("written" | "unchanged" | "refused", reason)` and never raises: the whole body, including the read, the parse, the path checks, the mkdir, the write and the mode restore, sits inside one handler for `OSError`, `ValueError` (which covers `UnicodeDecodeError` and `JSONDecodeError`) and `RecursionError`, which returns `"refused"` with the error text.
< - Otherwise create `.claude` when missing (`mkdir(parents=True, exist_ok=True)`), record the mode of an existing file (`stat.S_IMODE`), write `json.dumps(data, indent=2) + "\n"` with `atomic_write_text`, and, when the file existed, restore its recorded mode with `os.chmod`, because the helper always leaves a rewritten file at mode 0644 (`atomic_write_text`, line 197) and a person's file that was narrower must not be widened. Return `"written"`. A failure of the mkdir, the write or the mode restore returns `"refused"` with the error text and leaves the old file as it was (the helper removes its temp file on failure).
< - `atomic_write_text` (callers `cmd_prompt` line 805, `record_launch` line 1662, `write_record` line 518, `write_launch_result` line 244) and `read_settings` (caller `enforcement_preflight` line 998) are unchanged, so those callers behave as before; a file written by the new function parses with `read_settings` and carries no `disableAllHooks`, so `enforcement_preflight` (lines 1045-1055) adds no failure for it.
< Before the first edit of this task and again after its last edit, run `sha256sum ~/.claude/settings.json ~/.claude/WORKER-CONTRACT.md` and save both outputs in `./artifacts/t2-external-checksums.md` with a `date -u` timestamp each (Task 7 adds a last reading to the same file). Do not run `superclaude install` at any point of this plan; `make sync-dev` writes only inside the repository `.claude/` folder, not `~/.claude`.
< - `cmd_launch` (line 1739), `enforcement_preflight` (line 998) and `read_settings` (line 957) have no diff in this task, `git diff --name-only` for the whole change does not list `src/superclaude/skills/ccsession-tag/ccsession-orca`, and `./artifacts/t2-external-checksums.md` shows identical `sha256sum` output for `~/.claude/settings.json` and `~/.claude/WORKER-CONTRACT.md` before and after, so a change to either owner file makes the check fail.
< - Mode kept: an existing file at mode 0600 is still 0600 after the write.
< - Pass and fail rules: pass when the first read (prepared) and the second read show a bare `❯` on the input row and no text after it, and the control read showed text; fail when text follows `❯` in a prepared read, and then record which of the two switches (the setting or the environment entry) was present and whether the startup example or the next-prompt suggestion appeared, which settles the open facts in the Constraints.
< - It requires the first screen read of the prepared session before any prompt is sent, a control read of an unprepared session, and a second read after the multi-step turn, with a pass and fail rule for each, and it says the launch-without-prompt form is UNVERIFIED and names the fallback.
< - Last, after the procedure file is written, run `sha256sum ~/.claude/settings.json ~/.claude/WORKER-CONTRACT.md` once more and append the output with a `date -u` timestamp to `./artifacts/t2-external-checksums.md`; the three readings are identical, so no task of this plan changed either owner file.
```

AFTER (candidate)
```
> slug: TASK-WF-ownerDecisionC-20261130-213517
> - The file written into a worktree is `.claude/settings.local.json`. `.gitignore` line 127 (`.claude/*`, with `!.claude/settings.json` on line 128) ignores it; the planner confirmed that rule with `git check-ignore` when the plan was written, and the executor does not re-run it (Task 6 pins it inside pytest). It must never be staged. The only `.claude/` path that may ever be staged is `.claude/settings.json`; `make sync-dev` output under `.claude/` stays unstaged, and `make verify-sync` must pass before the end.
> - Function `prepare_worker_settings(wt: str) -> tuple[str, str]` returns `("written" | "unchanged" | "refused", reason)` and never raises: the whole body, including the read, the parse, the path checks, the mkdir and the write, sits inside one handler for `OSError`, `ValueError` (which covers `UnicodeDecodeError` and `JSONDecodeError`) and `RecursionError`, which returns `"refused"` with the error text.
> - Otherwise create `.claude` when missing (`mkdir(parents=True, exist_ok=True)`), record the mode of an existing file (`stat.S_IMODE`), write `json.dumps(data, indent=2) + "\n"` with `atomic_write_text`, which gets one optional keyword argument `mode` (default 0o644, so every existing caller behaves as before) that sets the temp file's mode before `os.replace`; pass the existing file's recorded mode when the file existed, so a narrower file is never published at 0644. Return `"written"`. A failure of the mkdir or the write returns `"refused"` with the error text (the helper removes its temp file on failure).
> - `atomic_write_text` (callers `cmd_prompt` line 805, `record_launch` line 1662, `write_record` line 518, `write_launch_result` line 244) is unchanged except for the one optional `mode` argument, and `read_settings` (caller `enforcement_preflight` line 998) is unchanged, so those callers behave as before; a file written by the new function parses with `read_settings` and carries no `disableAllHooks`, so `enforcement_preflight` (lines 1045-1055) adds no failure for it.
> The executor runs no checksum command and does not work around the launch-level guard: the coordinator, which is not guard-bound, takes the before reading (before `/sc:implement` is sent) and the after reading (after the worker reports done) of the two owner files and records both in `./artifacts/t2-external-checksums.md` with a `date -u` timestamp each. Do not run `superclaude install` at any point of this plan; `make sync-dev` writes only inside the repository `.claude/` folder, not `~/.claude`.
> - `cmd_launch` (line 1739), `enforcement_preflight` (line 998) and `read_settings` (line 957) have no diff in this task, `git diff --name-only` for the whole change does not list `src/superclaude/skills/ccsession-tag/ccsession-orca`, and the coordinator's before and after readings in `./artifacts/t2-external-checksums.md` show identical `sha256sum` output for the two owner files, so a change to either makes the check fail.
> - Mode kept: an existing file at mode 0600 is still 0600 after the write, and is never published at 0644: in one test that may import the script's helper, `os.replace` is patched to record the temp file's mode and raise, which shows 0600 and leaves the old file intact.
> - Pass and fail rules: pass when the first read (prepared) and the second read show a bare `❯` on the input row and no text after it, and the control read showed text; the second read counts as a pass only when the control's second read shows text after the prompt mark, where the control gets the same multi-step turn and is read at the same point, after a fixed wait until the input row is drawn and nothing is running; when the control's second read also shows none, record "next-prompt suggestion not exercised", which is not a pass; fail when text follows `❯` in a prepared read, and then record which of the two switches (the setting or the environment entry) was present and whether the startup example or the next-prompt suggestion appeared, which settles the open facts in the Constraints.
> - It requires the first screen read of the prepared session before any prompt is sent, a control read of an unprepared session, and a second read after the multi-step turn (the control gets the same turn and is read at the same point; a control second read with no text is recorded as "next-prompt suggestion not exercised" and is not a pass), with a pass and fail rule for each, and it says the launch-without-prompt form is UNVERIFIED and names the fallback.
> - `./artifacts/t2-external-checksums.md` holds the coordinator's before and after readings (Task 2) and they are identical, so no task of this plan changed either owner file; the executor runs no checksum command.
```

Role check, done by reading:
- **Candidate:** every AFTER line appears in the candidate plan at lines 6, 21, 40, 44, 59, 67, 73, 117, 159, 165 and 167.
- **Baseline:** every BEFORE line appears in the baseline plan at the same line numbers. A Grep hit confirmed each one, and line 44 matched on "restore its recorded mode".
- The roles are not swapped.

## Prior blockers

**MG-01 is resolved.** Decided by plan line 67 (AFTER): "The executor runs no checksum command and does not work around the launch-level guard: the coordinator, which is not guard-bound, takes the before reading ...".
- No command the executor must run still contains `.claude/settings`. Line 21 no longer asks for a hand run of `git check-ignore`, and line 167 drops the third `sha256sum`.
- The guard checks only the Bash command text and the path of an edit, never edit contents (launch-level-guard.sh lines 443, 753-754, 781). So the Task 6 `git check-ignore` that runs inside pytest is not seen.
- The guard governs only sessions the claim script launched (launch-level-guard.sh lines 5-7), so "the coordinator, which is not guard-bound" holds.
- The new arrangement has its own problem, reported as N1.

**MG-02 is resolved.** Decided by plan line 159 (AFTER): "the second read counts as a pass only when the control's second read shows text after the prompt mark, where the control gets the same multi-step turn and is read at the same point ... when the control's second read also shows none, record "next-prompt suggestion not exercised", which is not a pass". Line 165 restates this rule in the acceptance criteria.

**MG-03 is resolved.** Decided by plan line 44 (AFTER): "`atomic_write_text`, which gets one optional keyword argument `mode` (default 0o644 ...) that sets the temp file's mode before `os.replace`; pass the existing file's recorded mode when the file existed, so a narrower file is never published at 0644".
- `mkstemp` creates the temp file at 0600 (orca_worktree.py lines 191-193). The new `mode` replaces the fixed `os.chmod(tmp_name, 0o644)` at line 197, which runs before `os.replace` at line 198. So the replacement is never visible at a wider mode.
- The false sentence about a failed mode restore is gone. Line 40 no longer lists a mode restore.

## New findings

### N1: the checksum check in Tasks 2 and 7 cannot be passed when the executor checks it

**Grade:** Blocking (Decision). Broken plan check: the plan's own choice makes a check it states unrunnable as written.

**Where it came from:** introduced by this revision, as the fix for MG-01.

**Evidence:**
- Plan line 67 defines the after reading as taken by the coordinator "after the worker reports done".
- Two acceptance criteria require that reading:
  - Task 2, line 73: "the coordinator's before and after readings in `./artifacts/t2-external-checksums.md` show identical `sha256sum` output for the two owner files".
  - Task 7, line 167: "`./artifacts/t2-external-checksums.md` holds the coordinator's before and after readings (Task 2) and they are identical".
- `/sc:implement` checks each task against its acceptance criteria while that task runs, and moves the package to done only when every step passes.

**Wrong outcome:** when the executor checks Task 2 and Task 7, the after reading cannot exist yet, because it is only taken after the executor reports done. Following the text as written, the executor either:
- marks both tasks as not passing, so the run cannot finish; or
- records a pass with no evidence, so the check that no owner file changed (spec MF-02, source.md line 30) passes without being observed.

**Affected actions:** the Task 2 and Task 7 compliance checks and the package's move to done.

**Fix:** reword both criteria so they are not executor acceptance checks. For example:
- the executor checks only that the before reading exists, and
- the coordinator compares the readings after done, as a gate before it accepts the work.

### N2: the injected-failure test may not exercise the writer

**Grade:** Medium.

**Evidence:** plan line 117 says "in one test that may import the script's helper, `os.replace` is patched to record the temp file's mode and raise".
- "the script's helper" can mean `atomic_write_text` itself. A test that calls the helper directly with `mode=0o600` proves only that the helper honours `mode`.
- A writer that does not pass the recorded mode, and instead does a `chmod` after the write (the old design MG-03 rejected), would still pass both that test and the end-state "still 0600" test.
- The line does not say the patched `os.replace` must raise `OSError`. That matters if the test goes through `prepare_worker_settings`: its handler at line 40 catches only `OSError`, `ValueError` and `RecursionError`.

**Why Medium:** the required behaviour is stated clearly in Task 1 (line 44), so nothing named rests on this test alone. This is a check that a wrong implementation could pass.

### N3: Task 5 says both "do not import the script" and "may import"

**Grade:** Note.

**Evidence:** plan line 111 says "do not import the script", and line 117 allows one test to import it. The exception fits the test file: tests already load the script with `importlib.util.spec_from_file_location` (tests/skills/test_issue_orca_worktree.py lines 1689-1694 and 2195-2200). Only the wording conflicts.

## Follow-up candidates

- **N2 (Medium):** make line 117 say the test calls `prepare_worker_settings` on an existing 0600 file, and that the patched `os.replace` raises `OSError`. Then assert:
  - the temp file's mode at the moment of the rename is 0600,
  - the result is `refused`,
  - the original bytes and mode are intact.
- **N3 (Note):** at line 111, change "do not import the script" to "do not import the script, except the one test named under Mode kept".

## What I covered

- **The diff:** read in full, with each hunk checked against both plan files.
- **The prior findings:** REPORT.md and merged-reviewer-findings.md (MG-01 to MG-18). Only MG-01, MG-02 and MG-03 were re-decided.
- **The new `mode` argument:**
  - The existing callers at orca_worktree.py lines 247, 535, 824, 1674 and 1683 all pass the path and text positionally, so a keyword with a default changes nothing for them.
  - No test or document pins the helper's signature or docstring. The only mention outside the script, docs/designs/sc-issue-claim-pipeline-flag.md line 454, describes behaviour, not the signature.
  - The only 0600 mode assertions in the test file (lines 1463 and 2623) are on pending launch records, which `atomic_write_text` does not write.
- **The import test style:** fits the file's existing importlib and monkeypatch tests.
- **The coordinator takes the checksums:** this matches the plan's Constraints (line 19, where the coordinator relays approval; line 20, where Task 2 proves the owner files are unchanged). Nothing in src/superclaude/core/WORKER-CONTRACT.md forbids a coordinator from reading those files. The only `sha256` uses in the contract are plan hashes.
- **The launch-level guard:** read lines 1-120, 401-443 and 750-832 to confirm which text is scanned and which levels are denied.
- **The plan's own gate:** still passes. It has 7 tasks and 4 phases. Task 2 depends on Task 1, and Tasks 3 to 7 depend on Task 2, so every `Depends on` points to a lower task. There are no numbered or checkbox lines; Task 7's procedure contents are dash bullets.
- **Not checked:** whether `/sc:implement` has a way to defer an acceptance criterion to the coordinator (none is named in the plan); the plan or branch of issue 949; anything at runtime, since I ran nothing.

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "the after reading (after the worker reports done) of the two owner files", "refs": ["TASK-WF-ownerDecisionC-20261130-213517.md:67", "TASK-WF-ownerDecisionC-20261130-213517.md:73", "TASK-WF-ownerDecisionC-20261130-213517.md:167", "source.md:30"], "claim": "Task 2 and Task 7 acceptance criteria require the coordinator's after checksum reading, which the plan takes only after the worker reports done, so the executor cannot pass those checks when it runs them."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "in one test that may import the script's helper, `os.replace` is patched to record the temp file's mode and raise", "refs": ["TASK-WF-ownerDecisionC-20261130-213517.md:117", "TASK-WF-ownerDecisionC-20261130-213517.md:44", "orca_worktree.py:191-201"], "claim": "The injected-failure test may target atomic_write_text directly, so a writer that skips passing the recorded mode still passes both mode tests."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "do not import the script. Each test below is one function whose name starts with `test_ws`", "refs": ["TASK-WF-ownerDecisionC-20261130-213517.md:111", "TASK-WF-ownerDecisionC-20261130-213517.md:117", "test_issue_orca_worktree.py:1689-1694"], "claim": "Task 5 says not to import the script and then allows one test to import it; the exception is valid but unworded at line 111."}
{"prior": "MG-01", "status": "resolved"}
{"prior": "MG-02", "status": "resolved"}
{"prior": "MG-03", "status": "resolved"}
```

This was review 3 of 3, so under the review-loop rule N1 goes to the owner as an open blocking finding rather than to a fourth review. I did not check how `/sc:implement` handles a criterion that only the coordinator can satisfy after the run.
