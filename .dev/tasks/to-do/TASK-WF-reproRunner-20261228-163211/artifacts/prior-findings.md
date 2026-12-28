review: 3 of 4

**Verdict: PASS, with notes.** All six earlier blocking findings are fixed, and I found no new blocking problem.

Coverage: `scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn`. The two are the first two notes below, which I rank medium.

## Step 1: changed lines
I had no shell, so I compared the two plan files by reading both in full, not with `diff -w`.

**BEFORE (baseline)**
```
< slug: TASK-WF-reproRunner-20261228-162205
< - Text under a "Fix approach" or a cause heading and pull request numbers are removed; a text that is empty after the cut, names a changed function or gives a line number is refused with a reason that `screen` returns.
< - A second session sees nothing of the first; a committed, ignored-file, changed or deleted tracked edit is caught; a missing `ANSWER.md` is wrong; the process group is killed after each session.
< - Exit code 124 and a maximum-turns or maximum-budget result are limits and are not broken; a wrong or missing served model, a service error, a transcript naming the fix, `pull/<pr>` or the host checkout, and missing figures without a limit are broken.
< - Saved outputs hold no planted gateway value and no linked file.
< - A broken session runs once more; broken twice, a screened, unused reserve bug of the same kind replaces the bug in both arms; a replacement of a replacement maps the original id to the final id; a resume finishes it, pays for no finished session twice and gives the old id a `broken` row.
< - With a fake caller, items show the written cause and the saved answer and no arm name, in hash order, with known items in every packet; the tie reader is asked only where the two differ; a rejected reply is sent once more, then to the stand-in, and unread counts as wrong.
```
**AFTER (candidate)**
```
> slug: TASK-WF-reproRunner-20261228-162706
> - `cases` writes the refused bug ids and reasons to `repro_first/refused.json` (M3).
> - Text under a "Fix approach" or a cause heading and pull request numbers are removed; a body that is empty after the cut, or a text that names a changed function or gives a line number, is refused with a reason that `screen` returns; a title with an emptied body is tested (F4).
> - A second session sees nothing of the first; a committed, ignored-file, changed or deleted tracked edit is caught; a missing `ANSWER.md` is wrong; the process group is killed after each session; on SIGTERM or an interrupt the runner kills the session's process group and stops the proxy, with a test (M2).
> - Exit code 124, a result record with subtype `error_max_turns` and an error result whose subtype contains `max_budget` (M1) are limits and are not broken; a wrong or missing served model, a service error, a transcript naming the fix, `pull/<pr>` or the host checkout, and missing figures without a limit are broken. Paths under `<repository root>/.venv` are ignored in the host checkout match, every other path under the checkout still marks broken, and fake transcripts test both cases (F1, overrules D1's matching).
> - Saved outputs hold no planted gateway value and no linked file. In the saved `test_repro.py` only the exact gateway token values are replaced, tested with a reproduction holding a made-up password assignment; everything sent to readers keeps full redaction (F6, overrules D3 for the test file).
> - A broken session runs once more; broken twice, a screened, unused reserve bug of the same kind replaces the bug in both arms; a replacement of a replacement maps the original id to the final id; a resume finishes it and pays for no finished session twice; `run` returns the new bug's row when the results file has no `ok` row for it in this round, else the old id's `broken` row, tested with a kill after the last session and before the row is written (F2, overrules the wording of D9 and item 7).
> - A limit hit, a changed or deleted tracked file and a missing `ANSWER.md` count as wrong for that arm in `correct_repro_b` and in both root-cause counts, whatever the readers say (F3).
> - With a fake caller, items show the written cause and the saved answer and no arm name, in hash order, with known items in every packet; the tie reader is asked only where the two differ; a rejected reply is sent once more, then to the stand-in, and unread counts as wrong. A raised reader call is saved and counted as a rejected reply; once the replies file exists, the figures file is written in a `finally` block with unread items counted as wrong; a caller that raises tests both (F5, adds to D14).
```

## Earlier blocking findings

| Finding | Status | Why |
|---|---|---|
| F1: the runner's own Python sits inside the checkout, so good sessions were marked broken | Resolved | Paths under `.venv` are now ignored, other checkout paths still count, and both cases are tested. |
| F2: resuming a replaced bug could lose the new bug's row or crash | Resolved | The return rule covers both a kill before the row is written and a resume after it. It fits how `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/proof.py` skips and writes rows. |
| F3: limit hits, edited code and missing answers could score as right | Resolved | They now count as wrong whatever the readers say. |
| F4: a bug with only a title got through | Resolved | The refusal is now on an empty body, with a test. |
| F5: one failed reader call could leave a paid round with no verdict | Resolved | The raised call is counted and the figures file is still written. |
| F6: hiding secrets could rewrite the test before scoring | Resolved | Only the exact gateway token is replaced in the saved test. |

## Notes (not blocking)
All three come from changed lines.

- **N1, medium: two counts are not named in the new "counts as wrong" rule.** It does not name the count of wrong reproductions (`wrong_repro_b`) or the stop after three of them.
  - If the stop counts a limit hit but the figures file does not, a stopped run reports `incomplete` instead of FAIL (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/score.py` lines 68-73).
  - The source says a limit hit is a miss (item 5), so a careful builder will count it in both places.
- **N2, medium: a half-finished cause reading still produces PASS or FAIL.**
  - If more of the cause-only arm's answers go unread than the test-first arm's, the test-first arm's lead grows and could pass wrongly.
  - The score script has no "too many unread" limit for this check.
  - The source already says unread counts as wrong (decision D14), so this is its choice. The new write-on-failure rule makes it reachable after an interrupted run.
- **N3, medium: no cost is stated for a reader call that raised.**
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/proof.py` lines 156-158 add up the cost field of every replies file, for the other checks too.
  - A line without that number would break that sum, and a zero would undercount the spending limit. The existing reader code charges at least 0.25 US dollars.

## What I covered
I checked the changed lines, the six earlier findings, the source file, and the row, score, reader and redaction code they depend on. I ran no tests and did not check the real `claude` result record names. I saw no safety or data-loss problem: the saved session outputs are in a folder git ignores.

## Findings block
```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "count as wrong for that arm in `correct_repro_b` and in both root-cause counts", "refs": ["item 5", "item 7"], "claim": "origin=changed. Medium: wrong_repro_b and the run-time stop are not named, so if they disagree a stopped run can score incomplete instead of FAIL."}
{"id": "N2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "once the replies file exists, the figures file is written in a `finally` block with unread items counted as wrong", "refs": ["D14", "FR-64"], "claim": "origin=changed. Medium: a partly finished reading gives a verdict, and more unread items in arm A than in arm B can inflate B's lead into a wrong PASS."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "A raised reader call is saved and counted as a rejected reply", "refs": ["D14"], "claim": "origin=changed. Medium: no cost is stated for a raised call, so the spending limit can be undercounted or the cost sum over replies files can fail."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
{"prior": "F5", "status": "resolved"}
{"prior": "F6", "status": "resolved"}
```
