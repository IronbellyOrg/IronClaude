**FAIL.** There are 6 blocking findings and 3 medium ones. I read the code and ran nothing.

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672/`.

| Short name | Path |
|---|---|
| plan | `.dev/tasks/to-do/TASK-WF-reproRunner-20261228-162205/TASK-WF-reproRunner-20261228-162205.md` |
| source | `.dev/tasks/to-do/TASK-WF-reproRunner-20261228-162205/source.md` |
| design | `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/merged-requirements.md` |
| `proof.py`, `common.py`, `score.py`, `readers.py`, `live.py` | `.dev/eval-workspaces/exp-proof-checks/` |
| `sandbox.py` | `.dev/eval-workspaces/exp-autonomy-suite/` |
| `runner_env.py` | `src/superclaude/cli/review/decide/eval/` |

"Arm A" is the session that only looks for the cause. "Arm B" must first write a failing test.

**The 14 earlier blocking findings:** 13 are closed in both the new source and the plan. The fourteenth (refuse an empty bug description) is closed in the source but weakened in the plan (F4). Some of the new fixes bring new problems (F1, F2, F5, F6).

## Blocking

### F1. Good sessions will be marked broken because Python itself lives inside the checkout
This changes a decision (which sessions count as broken).
- **Evidence:**
  - The session's `PATH` and `UV_PYTHON` point at the runner's own Python (`sandbox.py:160`, `sandbox.py:166`).
  - That Python is in `<repository root>/.venv`, and the repository root is what `common.py:25` calls `REPO`.
  - Source D1 (line 47) marks any transcript naming that path as broken.
- **Consequence:**
  - `pytest -v` prints the interpreter's full path in its header. I know this from pytest itself and did not run it here. `which python` and library tracebacks print the path too.
  - Arm B has to run pytest, so its sessions will often be "broken". They get paid twice and the bug is replaced. A third replacement makes the whole check `incomplete`.
  - The fake program never prints these paths, so no test catches it.
- **Fix:** ignore paths under `REPO/.venv` when matching, and still match every other path under `REPO`. Add a fake transcript with a `.venv` path (not broken) and one with `REPO/src` (broken).

### F2. Resuming a replaced bug cannot do what the plan asks
This changes an acceptance check and can give a wrong verdict.
- **Evidence:**
  - `run` returns one row, and `proof.py:117-123` writes only that row.
  - The plan (line 73) wants one resume to finish the replacement and also give the old bug a `broken` row.
  - `score.py:60-64` looks only for the new bug's row.
- **Consequence:**
  - If the resume returns the old bug's `broken` row, the new bug never gets a row. The paid result is `incomplete`. This also happens if the run is killed during scoring, after all sessions are recorded.
  - If it returns the new bug's row when one already exists, `common.py:143-144` raises outside the error handler and the run dies.
- **Fix:**
  - If the new bug has no `ok` row for this round in the results file, return the new bug's row.
  - Otherwise return the old bug's `broken` row.
  - Test a kill after the last session and before the row is written.

### F3. A session that hit a limit, or edited product code, can still score as right
A required behaviour is missing from the checks.
- **Evidence:**
  - Source item 5 (line 24) and design lines 185-186 say a limit hit is a valid **miss**, and an edit makes that arm's reproduction **and cause** wrong.
  - The plan's line 60 says only that limits "are not broken", and line 59 only that edits are "caught".
  - The cause-judging task (line 82) cites items 9 and 10 and decision D14, not item 5.
- **Consequence:** a half-finished answer, or one from a session that changed the code, can be judged correct and still pass every check. That moves both pass lines.
- **Fix:** add checks that a limit hit, a changed or deleted tracked file, and a missing answer each count as wrong in `correct_repro_b` (correct reproductions) and in both root-cause counts, whatever the readers say.

### F4. A bug with only a title gets through
The plan's check contradicts the source.
- **Evidence:** source D7 (line 55) says "A **body** empty after the cut is refused". The plan's line 34 refuses a "**text**" that is empty. The text is title plus body, and there is always a title.
- **Consequence:** a bug whose whole body sits under a "Fix approach" heading is sent to paid sessions as a bare title.
- **Fix:** say "body" in the criterion and test a title with an emptied body.

### F5. One failed reader call can leave a paid round with no verdict
A required step is missing.
- **Evidence:**
  - The real caller raises on an ordinary failure (`live.py:71-76`).
  - The existing code that catches this is inside `readers.read` (`readers.py:141-146`). The plan reuses only the seat check and the caller.
  - Source D14 (line 70) lists bad replies, not raised errors, and refuses an existing replies file.
- **Consequence:**
  - A timeout can crash the judge after the replies file exists and before the figures file is written.
  - Every later attempt is refused, and `score.py:18-21` fails on the missing figures.
  - The only way out is a new round, which pays for every session again.
- **Fix:** save and count a raised call as a rejected reply. Write the figures file in a `finally` block, with unread items counted as wrong. Test with a caller that raises.

### F6. Hiding secrets can rewrite arm B's test before it is scored
This can give a wrong verdict.
- **Evidence:**
  - The session folder is removed before scoring (source D2 and D3), so the scorer only has the saved, redacted test.
  - The shared `redact` function changes more than the gateway token. It also rewrites any value after `token`, `secret`, `password` or `api_key` (`runner_env.py:70-77`, `214-218`).
- **Consequence:** a correct test containing a line such as `password = "example-value"` is altered and can score as wrong. Three wrong scores stop the run with FAIL.
- **Fix:**
  - In the saved test file, replace only the exact gateway token values. Alternatively, keep the original in a private folder used only for scoring.
  - Keep full redaction for anything sent to readers.
  - Test a reproduction that contains a fake password.

## Medium (not blocking)

- **M1. The exact "limit hit" words are not given.** The repository uses `error_max_turns` (`.dev/eval-workspaces/exp-subtract-first/sides.py:322`) and matches `max_budget` (`.dev/eval-workspaces/exp-autonomy-suite/judge.py:408`). A fake program with made-up words would pass, and real limit hits would be paid twice. Fix: name the strings in the plan.
- **M2. Stopping the runner is not checked.** Source D4 requires the session to be killed on interrupt, but the criterion covers only normal ends. `proof.py` handles no stop signal, so a plain `kill` can leave the session and the model proxy running. The leftover proxy then blocks the next start. Fix: handle the signal and test it.
- **M3. Bugs refused before the run are not recorded.** Because `cases` now swaps them itself, `proof.py` writes an empty replaced list. Design line 65 says each replacement is recorded. Fix: save the refused bug ids and reasons to a file in the check folder.

I did not run pytest, the proxy or `claude`, and did not check a real `claude` result record. Confirm F1 with one `pytest -v` run in the session environment.

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "anchor": "a transcript naming the fix, `pull/<pr>` or the host checkout, and missing figures without a limit are broken", "claim": "The session's Python is in <checkout>/.venv, so pytest -v headers, which python and tracebacks name the host checkout and mark good sessions broken, leading to double payment, replacements and incomplete."}
{"id": "F2", "severity": "MAJOR", "blocking": true, "anchor": "a resume finishes it, pays for no finished session twice and gives the old id a `broken` row.", "claim": "run returns one row, so a resume cannot both record the replacement bug and give the old id a broken row; following the text can leave the new bug with no row (incomplete) or crash on a duplicate ok row."}
{"id": "F3", "severity": "MAJOR", "blocking": true, "anchor": "Exit code 124 and a maximum-turns or maximum-budget result are limits and are not broken", "claim": "No task or check makes a limit hit a miss, or makes an edited or deleted tracked file or missing answer count as wrong in the reproduction and cause figures."}
{"id": "F4", "severity": "MAJOR", "blocking": true, "anchor": "a text that is empty after the cut, names a changed function or gives a line number is refused", "claim": "Source D7 refuses an empty body; the plan refuses only an empty text, so a title-only bug reaches paid sessions."}
{"id": "F5", "severity": "MAJOR", "blocking": true, "anchor": "a rejected reply is sent once more, then to the stand-in, and unread counts as wrong.", "claim": "A raised reader call is not handled: the replies file exists, no figures file is written, reruns are refused and the paid round can only be redone."}
{"id": "F6", "severity": "MAJOR", "blocking": true, "anchor": "Saved outputs hold no planted gateway value and no linked file.", "claim": "Scoring uses the saved redacted test, and the shared redact function rewrites password, token and api_key values, so a correct reproduction can score as wrong."}
{"id": "M1", "severity": "MAJOR", "blocking": false, "anchor": "a maximum-turns or maximum-budget result", "claim": "The real result subtype strings for limit hits are not pinned, so a fake can pass with strings the real program never sends."}
{"id": "M2", "severity": "MAJOR", "blocking": false, "anchor": "the process group is killed after each session.", "claim": "Kill on interrupt is not checked and proof.py handles no stop signal, so a session and the proxy can outlive the runner."}
{"id": "M3", "severity": "MAJOR", "blocking": false, "anchor": "with a refused bug keeps 8 `reproducible` and 2 `fixed` scored and a `reproducible` pilot.", "claim": "Bugs refused inside cases are recorded nowhere, although the design says each screening replacement is recorded."}
```
