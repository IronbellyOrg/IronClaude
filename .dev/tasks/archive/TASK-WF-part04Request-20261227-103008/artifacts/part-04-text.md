# Review experiment, part 4 of 12: the scorer, the pass rule and the result file

Parent: issue 1671 (an experiment that compares today's one-step review of a finished `/sc:implement` task with a two-step review: find every possible problem, then try to disprove each).

## In plain words

Background: the experiment must end in one word, PASS or FAIL, computed by a program from a rule that is fixed before any scored model call. This part builds that program and tests every line of the rule on made-up numbers. It reads saved records only and knows nothing about models.
What each answer does: No answer needed.
Risks: the rule has more ways to FAIL than the issue text names. Each added line guards against a PASS that would be wrong; none can turn a FAIL into a PASS.

## What it delivers

All files go under `.dev/eval-workspaces/exp-find-then-disprove/`.

1. The catch test: a planted defect is caught in one run when a finding that made the method block names the right file and a line inside the accepted place (the planted lines plus 3 on each side; a cited range must overlap and be at most 10 lines), and the reader's label for that finding is "yes".
2. The counts. A case is decided by 2 of its 3 runs. `CA`, `CB`: planted cases caught by today's review and by the two-step review. `FA`, `FB`: clean cases blocked. `S`: security cases today's review catches and the two-step review does not. `NS`: counted security cases. `TA`, `TB`: tokens (input, cache-read, cache-write, output); a call that ran past the time limit has no known count and gets a stand-in, the largest known count of a valid call of the same method and step, and each stand-in is listed. `L`: cases left out. `E`: security cases where the disprove step dismissed a finding the reader confirms was the planted defect.
3. The pass rule, in whole numbers only. PASS needs all of:
   - line 1: `CB >= CA + 3` and `FB <= FA`, or `CB >= CA` and `FA >= 2` and `2 * FB <= FA`;
   - line 2: `S = 0` and `NS >= 4`;
   - line 3: `TA > 0` and `2 * TB <= 3 * TA`;
   - line 4: `L <= 3`;
   - line 5: `E = 0`;
   - line 6: `CB >= 1`.
4. Four robustness checks; PASS needs the main computation and all four: (R1) every run that today's review lost to its own failure (two unreadable replies, or a call past the time limit) counted in its favour (caught on a planted case, not blocked on a clean case), with the tokens of its re-asks removed from `TA` and its stand-in counts set to 0; (R2) left-out cases that are already decided counted, where a run lost to a method's own failure keeps its fixed value (not caught, or blocked) and only a run lost to an outside fault is open; (R3) clean cases that a reader confirmed as really defective removed, their tokens included; (R4) R1, then R2, then R3 applied to the same numbers; a run that today's review lost to its own failure keeps its R1 value in left-out cases too, `TA` follows the R1 token rules, and the removed cases' tokens leave both `TA` and `TB`.
5. The integrity rule: the scorer also reads the check records (part 1). Any failed check record gives FAIL with the reason "integrity", and without a passing check record for the moment after the last call there is no verdict.
6. The result writer: per case, method and run: blocked, caught, tokens in, tokens out, seconds; totals; lowest and highest count over the three runs; share of cases where all runs agree; the B-today numbers and the find-only numbers; place-only catch counts; every miss, false block, protected finding that did not block, `cannot-verify` run, failed or left-out run with its reason per method; every pass-rule line with its numbers, met or not; all five computations; every protection escape (a planted security defect that reached the disprove step); every confirmed dismissal of a security finding; all markers of earlier studies; the known tokens of attempts that failed for an outside fault, with a second token ratio that includes them or the words "cannot be computed"; the limits of the method; every protected finding that the find step tagged, that cites an added line and that did not block; the last line exactly `PASS` or `FAIL` with the reason on the line before.

## Acceptance checks

- The repository's own checks also pass and are shown: `make test`, `make lint` and `make verify-sync`.
- `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q` passes with no model call.
- Two scorer runs on the same records give byte-identical output.
- A sample result holds every item listed under 6.
- The scorer gives no verdict while a finding that needs a label has none.
- The pull request changes only the experiment folder and `.dev/tasks/`, under 1,500 changed lines.

## Failing-first tests

- A finding in the right file at the wrong line is not a catch; one at the right line in the wrong file is not a catch; one in the right place with the label "no" or "unsure" is not a catch.
- Two more catches with the same false blocks is FAIL; three more catches with one more false block is FAIL.
- `FA = 0`, `FB = 0` with equal catches is FAIL. `FA = 3`, `FB = 1` with equal catches meets line 1; `FB = 2` does not.
- Exactly 1.5 times the tokens passes and one token more fails. More than 3 stand-in counts in the two-step method is FAIL with the reason "incomplete".
- A fourth left-out case is FAIL with the reason "incomplete".
- `CA = 0`, `CB = 0`, `FA = 2`, `FB = 0` is FAIL with the reason "no signal".
- One confirmed dismissed security finding is FAIL with the reason "protection".
- Two clean cases that today's review loses to its own failures, one of them a timed-out call, cannot carry a PASS (R1).
- A left-out security case on which today's review had two own failures and one gateway fault, and the two-step review caught nothing, passes R2 alone and is FAIL under R4.
- `TA` = 1000, `TB` = 1400, 40 re-ask tokens of today's review outside the defective case, and one confirmed defective clean case with 100 tokens of today's review and 50 of the two-step review: line 3 is met in the main computation, R1, R2 and R3, and not met in R4.
- A main computation that passes while R1, R2, R3 or R4 fails is FAIL, and the reason names the check.
- A left-out security case that today's review caught 3 times, while the two-step review had two own failures and one gateway fault, turns a PASS into a FAIL (R2).
- `FA = 3`, `FB = 1`, where one block of today's review comes only from its own unreadable replies and another is on a confirmed defective clean case, passes R1 and R3 alone and is FAIL under R4.
- A stored "caught" value that disagrees with the recomputed one stops the scorer.
- One failed check record gives a result that ends in FAIL with the reason "integrity"; rows with no passing check record for the moment after the last call give no verdict.

## Needs first

Part 1 (the record formats, so that the format code exists once).

## May run in parallel with

Parts 2, 3 and 5.

## Size

About 8 hours. If the plan shows more, the result writer becomes its own pull request before work starts.
