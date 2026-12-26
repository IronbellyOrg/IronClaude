review: 3 of 4

# Re-review of the repaired task plan for issue 1673, part 02 (the collector for the claim pre-check experiment)

<!-- Saved by the coordinator from the reply of the read-only re-reviewer (agent type reflect-reviewer, sonnet class), word for word, with one cut: the reviewer's Step 1 evidence block repeated the changed lines of the diff in full; it is replaced by a pointer to the same diff output, saved beside this file as cycle2.diff. -->

The verdict is FAIL. Both earlier blocking findings are resolved. The repair of the second one brings in one new blocking fault: after a rerun, claims whose history did not change can be listed for re-labelling, with no way to get off the list.

Words used: the *collector* is the script that reads past claims from GitHub. `round1` is its first collection command, and a *rerun* is running it again. `derive` rebuilds the saved files without reading GitHub. A *reader case file* is the text about one claim that two small models read and label. FROZEN is the analysis plan `.dev/eval-workspaces/exp-claim-preflight/plan.md`. PRIOR is the previous review report, `.dev/reflect/pre-issue1673Part02O-20261225234403/REPORT.md`. CANDIDATE is `.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-002540/TASK-WF-issue1673Part02O-20261226-002540.md`, BASELINE is `.dev/tasks/archive/TASK-WF-issue1673Part02O-20261225-233753/TASK-WF-issue1673Part02O-20261225-233753.md`. CANDIDATE:n and FROZEN:n mean line n of that file.

## Step 1: Evidence block

The changed lines are the output of `diff -w BASELINE CANDIDATE`, saved as `cycle2.diff` beside this file: the slug line (mechanical), the description and one test of Task 6 (lines 131 and 136), and the description and one test of Task 7 (lines 150 and 161). Lines starting `<` are BEFORE (baseline), lines starting `>` are AFTER (candidate).

## Earlier blocking findings

**D-M1 (a pull request opened after the last allowed day could reach the readers): resolved.**
- The description now leaves such a pull request out of the reader case file.
- It states the one limit, a branch name that carries the issue number, and records it as a fault of the frozen plan.
- The test covers one second after the cutoff (absent) and exactly at the cutoff (shown).
- The other routes are closed by the existing rule that drops events, comments and commits dated after the cutoff.
- The test is a little narrower than the rule (F2 below), which does not reopen the finding.

**D-M3 (a rerun could report changed claims as unchanged): resolved.**
- Claims are now compared with a separate fingerprint list that `derive` never writes and a rerun never refreshes.
- A stopped rerun followed by a plain `derive`, and two reruns in a row, both still print the changed claim.
- A claim with no line is printed.
- The repair errs too far the other way (F1).

## New findings

### F1 (blocking, origin=changed): claims with unchanged history are ordered to be labelled again, permanently

**Where:** CANDIDATE:150, with the test at CANDIDATE:161.

**Mechanism:** only a first run ever writes lines into `reader-cases.sha256`. A rerun only removes them. No step puts a line back.

This goes wrong in two ways:

- **A first run that stops.** The first run writes the claim list early. If it then stops (the plan itself names a failing `git` call as a stop), the fingerprint list is never written. Every later run counts as a rerun, so the list is never created. Every claim is then printed under "labels to remove and read again" on every rerun, including after the claims have been labelled.
- **A claim that was read again.** A claim changes, is printed and is labelled again from the new file. At the next rerun, which the plan requires whenever the collector changes after round 1, it is printed again although nothing changed. A real second change looks exactly the same, so the coordinator cannot safely skip it.

**Why it is wrong:** FROZEN:208 says a rerun "keeps the labels of claims whose collected history is unchanged, has the others read again". The candidate says the opposite for these claims: "a claim once printed is printed by every later rerun".

**Effect:** valid labels are thrown away, the owner has to confirm "wasted" labels again, and a second reading can give a different label for an unchanged history.

**Ground:** Decision. It changes which labels are removed and read again after a rerun, which is required behaviour and is tested.

**What closing it needs:** the plan must say when a line is written again after a claim has been read again. It must also say that a run which completes creates the list if a stopped first run never did. The "second rerun in a row" test should apply to a claim that has not been read again yet.

## Follow-up candidates (not blocking)

- **F2 (medium, origin=changed):** the new test only requires "no title or text" for a pull request opened after the cutoff. A file that still listed its number, branch and state would pass, although the description says the pull request is left out. The test should require that no entry for it appears in Block 4 (the pull request block).
- **F3 (note, origin=changed):** the test bullet also requires `./artifacts/plan-faults.md` to name the branch-name limit. It should say this is checked by reading the file, not by a test in the test file. A test that read it would break when the task folder moves from `to-do/` to `done/`.

The other medium findings, notes and open items of PRIOR are outside this review and were not re-checked.

## What I covered

- I read the review prompt file, PRIOR, the saved diff, the whole candidate and the whole frozen plan.
- I read lines 1 to 10 and 125 to 184 of the baseline, which hold every changed line.
- I reviewed only the changed lines and the two earlier blocking findings. The slug line change is mechanical.
- I checked the new fingerprint list against `derive`, `round2`, `check-counts`, `check-labels` and `draw`. None of them writes or reads it in a way that conflicts. The conflict is with the frozen plan's rerun rule.
- Self-check, by reading: the quoted AFTER lines are in the candidate and the quoted BEFORE lines are in the baseline.
- I ran no commands or tests and did not recompute any sha256.

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "a first run writes it after `derive`, one `sha256sum` line per reader case file; `derive` never writes it, and a rerun only removes from it the lines of the claims it prints", "anchor2": "so a claim once printed is printed by every later rerun", "refs": ["FROZEN:208", "Task 7"], "claim": "After a stopped first run, or after a claim has been read again, every later rerun orders labels removed for claims whose history is unchanged, against the frozen plan's rule that those labels are kept."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A pull request created one second after the cutoff has no title or text in the file", "refs": ["FROZEN:200", "Task 6"], "claim": "A reader case file that still lists the number, branch and state of a pull request opened after the cutoff would pass the test."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and `./artifacts/plan-faults.md` names the branch-name limit (D-M1)", "refs": ["Task 6"], "claim": "The bullet does not say this is a manual check, and a test that read the task package file would break once the package moves."}
{"prior": "D-M1", "status": "resolved"}
{"prior": "D-M3", "status": "resolved"}
```
