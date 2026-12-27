review: 3 of 4

## In plain words

Background: Third review of the plan for issue 1937 (the plan workflow skips its repair pass for Medium findings of a two-reviewer review). It checks only what the last repair changed, plus the two earlier blocking findings.
What each answer does: No answer needed. The verdict is PASS; the plan workflow moves on by its own rules.
Risks: Nothing was run; all of this comes from reading files. One narrow case (a later run that resumes after an unfinished final review) can record too high a count of unreadable findings.

## Step 1: evidence block

Source of the lines: the `diff -w BASELINE CANDIDATE` output supplied by the coordinator.

BEFORE (baseline)

```text
< slug: TASK-WF-issue1937HttpsGi-20261227-011318
< - `grep -n 'src/superclaude' src/superclaude/skills/sc-reflect-protocol/refs/report-template.md` shows no hit, and the same command on `src/superclaude/skills/sc-reflect-protocol/SKILL.md` shows no hit that this task added (compared with the commit before the task; evidence `./artifacts/t4-paths.md`).
< - Section 6: add `medium_unreadable` to the keys `mark` writes and say what the option does (the key, and the `unresolved` item when the count is 1 or more). Add `--medium-unreadable <n>` to every form of the final `mark` call (the clean re-review, the call after a Medium pass, route `none`, and `escalate`) for a run in which `medium-ids` was called. `<n>` is the `unreadable` of the run's last `medium-ids` output read before a Medium pass was placed, or of the run's last `medium-ids` output when no Medium pass was placed. A run that never called `medium-ids` does not pass the option.
< `src/superclaude/skills/sc-workflow-protocol/SKILL.md`: in Wave 4R, the sentence on the final `mark` call also names `--medium-unreadable <n>` for a run in which `medium-ids` was called. In Wave 5, add `medium_unreadable` to the contract lines that Wave 5 keeps, and say that Wave 5 keeps the `unresolved` item that `mark` added.
< - Red first: the new wording tests find, in the skill folder and in the twin folder: in section 1 of `refs/remediation.md` the definition of the same finding and the skipped source; in section 2a no "per unreadable id"; in the incomplete final review bullet and in section 6 `--medium-unreadable`. Evidence `./artifacts/t5-red.md` and `./artifacts/t5-green.md`.
```

AFTER (candidate)

```text
> slug: TASK-WF-issue1937HttpsGi-20261227-020917
>   - (N2) After a Medium pass, an unreadable finding that two reviews both report is counted twice: nothing identifies it.
> - (N2) `medium-ids` gets the flag `--reviews-only` (`medium_ids(..., reviews_only=False)`): the sources are the `--review` reports alone, without any `artifacts/prior-findings.md`, and the output keeps its four keys. It counts the reviews made after a Medium pass, because the saved report of a placed package states the count given to `place`, which can be the combined count of several reports.
> - Red first (N2), two reviews in sequence: the review before the pass gives `unreadable` 0; `place --route medium` saves it with a stated count higher than its readable Medium rows; the final review holds a line that is not JSON and has no stated count; `medium-ids --reviews-only --review <final review>` prints `unreadable` 1; `mark --medium-unreadable 1` (0 plus 1) records `medium_unreadable: 1` and the `unresolved` item.
> - `grep -n 'src/superclaude' src/superclaude/skills/sc-reflect-protocol/refs/report-template.md src/superclaude/skills/sc-reflect-protocol/SKILL.md` shows no hit that this task added (compared with the commit before the task, evidence `./artifacts/t4-paths.md`) (N1).
> - Section 6: add `medium_unreadable` to the keys `mark` writes and say what the option does (the key, and the `unresolved` item when the count is 1 or more). Add `--medium-unreadable <n>` to every form of the final `mark` call (the clean re-review, the call after a Medium pass, route `none`, and `escalate`). Say how `<n>` is found (N2):
>   - No Medium pass was placed: the `unreadable` of `REM medium-ids --package <package under review> --review <the REPORT.md of its last review>`, run before the final `mark`, also when the run has not called `medium-ids` before.
>   - A Medium pass was placed: the `unreadable` of the output that gave the pass its ids, plus the `unreadable` of one `REM medium-ids --package <dir> --reviews-only --review <report> [--review <report> ...]` call that names every complete review made after the pass (the final review and any later one). With no such review, the first number alone.
>   - Only reviews and outputs of the current plan count, never those of a plan that was regenerated.
> `src/superclaude/skills/sc-workflow-protocol/SKILL.md`: in Wave 4R, the sentence on the final `mark` call also names `--medium-unreadable <n>`, with `<n>` found as section 6 of `refs/remediation.md` says (N2). In Wave 5, add `medium_unreadable` to the contract lines that Wave 5 keeps, and say that Wave 5 keeps the `unresolved` item that `mark` added.
> - Red first: the new wording tests find, in the skill folder and in the twin folder: in section 1 of `refs/remediation.md` the definition of the same finding and the skipped source; in section 2a no "per unreadable id"; in the incomplete final review bullet and in section 6 `--medium-unreadable`; in section 6 `--reviews-only` (N2). Evidence `./artifacts/t5-red.md` and `./artifacts/t5-green.md`.
```

## Prior blocking findings

In this report, "plan" is the candidate file, `remediate.py` is `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, and "repair rules" is `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`.

**N1 (the report-template check could not pass): resolved.** Plan line 146 now asks only for no hit that the task added, on both files. The five hits already in the template (lines 91, 94, 169, 177 and 236, confirmed by search) no longer make the check fail.

**N2 (unreadable findings of the final and later reviews were not recorded): resolved.** The failing case of the prior report (0 before the pass, a broken line in the final review) now gives 0 plus 1. The four bounds of the prior report hold:

- **No false count from a combined number.**
  - After a pass, `--reviews-only` leaves out the saved reports and so their stated counts (plan lines 105 and 165; `remediate.py:1739-1741`).
  - Without a pass, saved reports are still read (plan line 164), but each placement in that chain is a repair of blocking findings.
  - Such a repair happens only with at least one blocking finding (`remediate.py:140-160`), and the combined count is used only with none (repair rules line 13).
- **Stopped runs have a named call.** Plan line 164 covers a run without a pass. Plan line 165 covers a run with one, including "the first number alone" for an unfinished final review (plan line 162).
- **Only the current plan counts.** Plan line 166 says so.
- **A test runs both reviews in sequence.** Plan line 109 checks the number that reaches `mark`. The flag does not exist today, so the test fails first. If the flag still read the saved report, the higher stated count would push the result above 1 and the test would fail.

The new flag fits the code. `medium_ids` builds the `--review` sources first (`remediate.py:1725-1729`) and adds saved reports in a separate walk (`remediate.py:1730-1756`), so leaving the walk out keeps the output shape. `place` needs no change. Task 3 covers the script's twin copy (plan line 97), line 173 covers the wording test, and the Task 3 `Start state:` bullet (line 118) still holds. I found no unchanged line that contradicts a changed one.

## New findings

**Q1, Medium, origin=changed (plan lines 164-165).** The plan splits the cases into "a Medium pass was placed" and "no Medium pass was placed", without saying whether an earlier, unfinished run counts.

- An unfinished final review stops a run with the pass already placed and no plan checksum recorded (repair rules line 105).
- A later run on that package that reads this as "no pass in this run" follows line 164. That call reads the saved report with the combined count (`remediate.py:1739-1741`), so it can record more unreadable findings than exist.
- Read the other way, line 165 needs an output the new run does not have.
- It is Medium because it needs a resumed run and one of two readings, and the error only overstates the count.
- Repair: say which case a resumed run falls in and where its first number comes from.

**Q2, Note, origin=changed (plan line 34).** The known limit names double counting only after a Medium pass. The path without a pass (line 164) adds up the unreadable lines of the last review and of each saved report, so the same double count can happen there. This is how `medium-ids` already behaves. Repair: remove "After a Medium pass" from the limit.

## Follow-up candidates

- Q1 (Medium): a resumed run after a placed Medium pass has no stated rule (plan lines 164-165).
- Q2 (Note): the known limit is narrower than the behaviour (plan line 34).

## Coverage

Checked:
- The changed hunks (plan lines 6, 34, 105, 109, 146, 163-166, 170 and 173).
- `remediate.py` and the repair rules in full, and lines 80-111 of the workflow `SKILL.md`.
- The search for `src/superclaude` in the report template.
- The review folders under `.dev/reflect/`: the file listing shows no `return-contract.yaml` beside any recorded re-review or final review, so `--reviews-only` picks up no stated count from them.
- The quoted BEFORE and AFTER lines, found in their files by search.

The prior report's Medium findings N3 to N7 are not reported or counted again, and no changed line makes one materially worse.

Not checked: no test or command was run. I did not verify the file checksums, the script's twin copy, unchanged plan text outside the dependencies above, or the two recorded review reports that issue 1937 names. A copy of this report sent by message to the team lead was refused by the launch-level guard hook, so this reply is the only copy.

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "Q1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "No Medium pass was placed: the `unreadable` of `REM medium-ids --package <package under review>", "refs": ["N2", "Task 5"], "claim": "A later run resuming after a placed Medium pass has no stated rule and can record the combined stated count's gap as unreadable findings."}
{"id": "Q2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "(N2) After a Medium pass, an unreadable finding that two reviews both report is counted twice", "refs": ["N2"], "claim": "The known limit names the double count only after a Medium pass, but the path without a pass can count an unreadable finding twice too."}
{"prior": "N1", "status": "resolved"}
{"prior": "N2", "status": "resolved"}
```
