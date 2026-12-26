review: 4 of 4

# Re-review of the repaired task plan for issue 1673, part 02 (the collector for the claim pre-check experiment)

<!-- Saved by the coordinator from the reply of the read-only re-reviewer (agent type reflect-reviewer, sonnet class), word for word; repository paths are written relative to the checkout root. -->

The verdict is PASS. The one earlier blocking finding is resolved and the repair brings in no new blocking fault. There is one medium follow-up (G1).

Words used: the *collector* is the planned script that reads past claims from GitHub. `round1` is its first collection command, and a *rerun* is running it again. A *reader case file* is the text about one claim that two small models read and label. The *fingerprint list* is `reader-cases.sha256`, which holds one hash per reader case file. The *frozen plan* is `.dev/eval-workspaces/exp-claim-preflight/plan.md`. The candidate is `.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003219/TASK-WF-issue1673Part02O-20261226-003219.md`, the baseline `.dev/tasks/archive/TASK-WF-issue1673Part02O-20261226-002540/TASK-WF-issue1673Part02O-20261226-002540.md`, the previous report `.dev/reflect/re3-issue1673Part02O-20261226003146/review-3.md`.

## Step 1: Evidence block

The changed lines come from `cycle3.diff` beside this file. They are line 6 (the slug, mechanical), line 150 (the `round1` description) and line 161 (one test bullet). The changed sentences follow.

**BEFORE (baseline), line 150**

> `reader-cases.sha256` lies in the output folder, outside `raw/`: a first run writes it after `derive`, one `sha256sum` line per reader case file; `derive` never writes it, and a rerun only removes from it the lines of the claims it prints, so a claim once printed is printed by every later rerun (D-M3).

**AFTER (candidate), line 150**

> `reader-cases.sha256` lies in the output folder, outside `raw/`: a run that completes and finds no such file (a first run, or a rerun after a first run that stopped) writes it after `derive`, one `sha256sum` line per reader case file, and prints that none changed, since no claim was read yet (F1); `derive` never writes it, and a rerun that finds it only removes from it the lines of the claims it prints, so a claim once printed is printed by every later rerun until it is read again, after which the coordinator appends its `sha256sum` line again (F1, D-M3).

**BEFORE (baseline), line 161**

> a second rerun in a row prints it again, also when its replies are back to the first ones; and a claim with no line in `reader-cases.sha256` is printed.

**AFTER (candidate), line 161**

> a second rerun in a row, before it is read again, prints it again, also when its replies are back to the first ones; and a claim with no line in `reader-cases.sha256` is printed. Tests also show (F1): once the line of the changed issue's current reader case file is appended, the next rerun does not print it; and after a first run stopped at the failing git runner, two reruns with unchanged replies both print that none changed, and the first of them writes `reader-cases.sha256`.

## Earlier blocking finding

**F1 (claims with unchanged history were ordered to be labelled again, permanently): resolved.**

- **A first run that stops:** the next run that completes now creates the fingerprint list and prints that none changed. A new test covers this with two reruns in a row.
- **A claim that was read again:** the plan now says who writes its line back and when (the coordinator, after the new reading). A new test shows that the next rerun then does not print it.
- **The frozen plan's rule (line 208):** it says to keep the labels of unchanged claims and have the others read again. Both of the cases above now follow it.
- **The older protection still holds:** a claim that changed stays listed until it is read again, including after a stopped rerun.
- **The tests can tell right from wrong:** a collector that never removed a line would fail the case where the replies go back to their first values. One that never created the list after a stopped first run would fail the two-rerun test.

## New findings

### G1 (medium, not blocking, origin=changed): the step that writes the line back is easy to miss

**Where:** candidate line 150, "after which the coordinator appends its `sha256sum` line again".

**What is wrong:** this is a manual step for whoever runs the collection later. It appears only inside this build task's description. No task has the collector print it, or writes it into a note that the person running the collection would read. The plan also does not say what file path the appended line must carry to match.

**Effect:** if the step is missed, a claim that was already read again is listed again on the next rerun.

**Why it does not block:** the required behaviour is stated and tested. What is weak is only how the instruction reaches the person who must follow it.

**Possible fix, for the later pass:** have the collector print one line under the heading, saying to append the claim's `sha256sum` line, with its path, after the new reading.

## What I covered

- I read the review prompt file, the previous report, the saved diff, the whole candidate, the whole frozen plan and lines 144 to 163 of the baseline.
- I reviewed only the changed lines and the earlier blocking finding. The previous report's medium finding and note were left out, as instructed.
- Self-check, by reading: each quoted AFTER sentence is in the candidate and each quoted BEFORE sentence is in the baseline.
- I ran no commands or tests and did not recompute any sha256. I did not check whether a later part's instructions, outside this plan, already carry the manual step in G1.

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"id": "G1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "after which the coordinator appends its `sha256sum` line again (F1, D-M3)", "refs": ["FROZEN:208", "Task 7"], "claim": "The manual step that writes a claim's fingerprint line back appears only in the build task's description, so whoever runs the collection may miss it and see an already re-read claim listed again."}
{"prior": "F1", "status": "resolved"}
```
