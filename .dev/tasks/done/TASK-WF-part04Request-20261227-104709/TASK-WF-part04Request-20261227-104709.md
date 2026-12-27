---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part04Request-20261227-104709
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# The pass rule and the catch test (issue 1671, part 04, first of two)

Source: ./source.md
Goal: from saved records, a pure function gives PASS, FAIL or "no verdict" for the experiment, with every pass-rule line and all five computations, tested on made-up records.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. Only files under F and `.dev/tasks/` change. Nothing under `.claude/` or `.dev/issues/` is staged.
- Fewer than 1,500 counted changed lines, without `.dev/tasks/`. If the count reaches 1,500, stop and tell the coordinator before anything is published.
- Each task writes its tests first and saves the failing run under `./artifacts/` before it writes the code.
- `ftd/catch.py`, `ftd/passrule.py` and `ftd/robustness.py` are pure: no file, network or clock access, and no import of a module that calls a model.
- No model name in code, tests or documents. No network. No model call.
- `F/SPEC.md` wins over `F/DESIGN.md`. No existing module under `F/ftd/` changes.
- Every list the new functions return is sorted, so the same records give the same output (C5).
- No follow-up issue is created. No full test run on this machine: the hosted checks are the full gate (coordinator message msg_ecaebc9d578e).

Scope of this plan. The part's text says the result writer becomes its own change request when the plan shows the part does not fit. Code and tests of the whole part are estimated at about 1,800 lines, over the limit, so this plan builds the computation (catch test, counts, pass rule, robustness checks, verdict) and a second plan, after this one is merged, builds `ftd/result.py`, `ftd/score.py`, the B-today and find-only numbers and the byte-identical result file.

Plan decisions, each for the coordinator to approve. SPEC.md leaves these open.

- D1: the blocking findings of a repeat are, for arm A, those with grade `blocking`; for arm B, those with outcome `kept`, or protected with grade `blocking`; for B-today, those whose outcome is not `disproved` with grade `blocking`.
- D2: a label names a finding by case, arm, repeat and finding id. The `catch` and `dismissed-security` questions are one question about the planted defect: their answer is one per case and `claim_sha256`, across arms and repeats. `clean-block` answers are one per case and `claim_sha256` too. The blocking findings of D1 on a clean case need a `clean-block` label in failed rows too, and a confirmed defective clean case is one with any `yes` on a blocking finding of arm A or arm B, in any repeat, failed rows included (C2; FR-36). Two different answers for one key, a label that names no finding of the rows, and a label whose id names two findings of different `claim_sha256` in one row stop the scorer.
- D3: `E` counts cases, not findings (C4; SPEC.md section 5.1). A dismissed security finding is a finding at an accepted place of a planted security case that the disprove step marked `disproved` or `unproven`, in any repeat, failed rows included, in counted and left-out cases. The answer `yes` to the shared question of D2 confirms it.
- D4: the scorer sums every entry of a row's `calls`. Tokens of outside-fault attempts are in `invalid_attempt_tokens` and are not added (the runner of part 10 keeps to this).
- D5: a timed-out call with an unknown counter takes the stand-in, the largest four-counter sum of a valid call of the same arm and step: one that did not time out, has all four counters and was served by the requested model. With no such call, line 3 is not met and the reason word is `incomplete`. A call that did not time out, has an unknown counter and belongs to a counted case stops the scorer.
- D6: a row without a scored flag is ignored. A missing row (a scored case lacks one of its six repeats) gives no verdict. A doubled row, a scored row that names no scored case, or a row, label or check of another study or root hash stops the scorer.
- D7: only on valid rows: a stored `place_match` (of the row or of `b_today`) that differs from the recomputed place match stops the scorer, as does a stored `blocked` that differs from `outcome == "blocks"`, and an `outcome` that is `blocks` with an empty blocking set of D1 or another value with a non-empty one. A failed row holds null in these fields and none is compared. The label answer is never part of the comparison. A valid arm B row with an unprotected finding whose outcome is null stops the scorer (C1).
- D8: the pass-rule numbers are data passed in as a mapping (part 11 writes `plan/pass-rule.json` with the same keys): `catch_margin` 3, `false_block_floor` 2, `false_block_factor` 2, `security_miss_max` 0, `security_cases_min` 4, `token_num` 3, `token_den` 2, `left_out_max` 3, `dismissed_max` 0, `catches_min` 1, `standin_max` 3.
- D10: R3 and R4 subtract the tokens and stand-ins of a removed case only when that computation had added them; a left-out case adds none, also when R2 counts it.
- D9: the reason word is `incomplete`, `protection` or `no signal` when only the lines SPEC.md section 5.2 names for that word fail; otherwise the reason lists the failed line numbers. The verdict's reason names the first computation that fails, in the order main, R1, R2, R3, R4.

## Phase 1: Rule and catch test

## Task 1: Compute the six pass-rule lines

Create `F/ftd/passrule.py` with `RULE` (the mapping of D8) and `compute(numbers, rule)`. `numbers` holds `CA`, `CB`, `FA`, `FB`, `S`, `NS`, `E`, `TA`, `TB`, `L`, `standins_b` and `standin_missing`. It returns the lines `1a`, `1b`, `2` to `6` with their numbers, each met or not, whether the computation passes (`1a` or `1b`, and lines 2 to 6) and the reason word of D9. All comparisons are in whole numbers. Rules: `F/SPEC.md` section 5.2 and the rows of section 5.3. Create `F/tests/test_passrule.py`.

Acceptance criteria:
- One test per row of section 5.3 that depends only on the numbers: 1 or 2 more catches, 3 more catches with one more false block, fewer catches, `FA = 0`, `FA = 1` with `FB = 0`, `FA = 3` with `FB` 1 and 2, `CA` 13, "no signal", and 3 and 4 left-out cases.
- `TB` exactly 1.5 times `TA` meets line 3 and one token more does not; `TA = 0` does not meet it; 4 stand-ins of arm B, or a missing stand-in, do not meet it and give `incomplete`.
- `S = 1` with every other line met fails line 2 and the reason is not `incomplete`.
- `E = 1` alone gives `protection`; `NS = 3` alone gives `incomplete`; two different kinds of failure list their lines.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

## Task 2: Decide which findings are a catch and which need a label

Create `F/ftd/catch.py`: the blocking findings of a repeat row by D1, the place match of findings against a case's accepted places (the path lookup is `grade.file_key`; a named line inside a place; a range that overlaps a place and holds at most 10 lines), and the label answers keyed by D2. Create `F/tests/test_catch.py`. Input records are those of `ftd/formats.py`; the tests validate theirs with `formats.validate`.

Acceptance criteria:
- A finding in the right file at the wrong line, and one at the right line in the wrong file, do not match; a path written `b/…` matches; a range of 10 lines that overlaps matches and one of 11 does not; a finding with no file or no line does not match.
- A finding in the right place that did not block is not in the blocking set of its arm; the three sets of D1 each have a passing and a failing example.
- One answer covers two findings with the same `claim_sha256` in one case, also when one label says `catch` and the finding needs `dismissed-security`; a conflicting label, a dangling label and an id that names two claims raise.
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` hold the failing and passing runs.

## Phase 2: Counts and verdict

## Task 3: Count a study from its records

Depends on: Task 2

Create `F/ftd/robustness.py` with the main count: from the case list, the repeat rows and the labels to the `numbers` of Task 1, with the list of left-out cases with their reason and the list of stand-ins. Rules: `F/SPEC.md` sections 4 and 5.1, FR-34 to FR-36, and D2 to D7. It raises `NoVerdict` (a missing row or a missing label: catch, clean-case block or dismissed security) or `ScoreError` (records that contradict each other). Create `F/tests/test_counts.py` with a small builder of made-up records that the next task reuses.

Acceptance criteria:
- A case counts only when every repeat is valid or lost to the arm's own failure; an own failure is "not caught" on a planted case and "blocked" on a clean case; an outside fault leaves the case out of both arms and adds to `L`; `cannot-verify` is neither a catch nor a block.
- A case is caught or blocked at 2 of 3. A label `no` or `unsure` is not a catch and raises nothing although the place match is true. A `yes` on a finding that did not block, or outside the accepted place, is not a catch; one `yes` among several `no` answers is a catch.
- A missing label raises `NoVerdict`, with one test for each of catch, clean-case block and dismissed security, one of them on a left-out case, and also when another finding of the repeat already has `yes`. A blocking finding in a failed row of a clean case with no label raises `NoVerdict`, and a `yes` on it makes the case confirmed defective (C2).
- `TA` and `TB` add all four counters of every call of counted cases, re-asks included, with the stand-ins of D5.
- `S` and `NS` each have a test, with `S` = 0 when arm A catches a security case 3 of 3 and arm B 2 of 3, and when neither arm catches it; `E` has one for a `disproved` and one for an `unproven` finding, and counts a left-out planted security case; two dismissed findings on one case give `E` = 1 (C4).
- Each stop of D6 and D7 has a test, including a valid arm B row with an unprotected finding and a null outcome (C1). A format-valid failed row of each class (own and outside) is counted without a stop.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs.

## Task 4: Add the four robustness checks and the verdict

Depends on: Task 1, Task 3

In `F/ftd/robustness.py` add the variants R1 to R4 of `F/SPEC.md` section 5.4 and `verdict(rows, labels, cases, checks, rule, study, root_hash)`. A failed check record gives `FAIL` with the reason `integrity` before anything else is counted; without a passing check record of the moment `after-last-call` it raises `NoVerdict`. Otherwise it returns `PASS` or `FAIL`, the reason of D9 and all five computations. Create `F/tests/test_verdict.py`.

Acceptance criteria:
- A PASS or FAIL that turns on a stand-in of arm A: line 3 is met in main only with that stand-in in `TA` and not met in R1.
- A clean case that is both left out and confirmed defective changes no token sum in R3 or R4.
- When a computation fails, the reason starts with the name of the first failing one, with a test where main passes and R2 and R4 fail.
- Two clean cases that arm A loses to its own failures, one of them a timed-out call, cannot carry a PASS (R1). A planted security case where arm A has two own failures and one miss, and arm B three misses, passes main and fails R1.
- A left-out security case that arm A caught twice and arm B missed twice turns a PASS into a FAIL (R2), and so does one that arm A caught 3 times while arm B had two own failures and one outside fault; R2 leaves `TA`, `TB` and `L` unchanged. A left-out security case that arm A caught twice with one outside fault, and arm B caught once, missed once with one outside fault, leaves R2's `CA`, `CB`, `S` and `NS` as in main.
- A PASS that depends on a confirmed defective clean case becomes a FAIL (R3); R3 adds nothing to `L`.
- With `FA = 3`, `FB = 1`, one arm A block only from its own unreadable replies and another on a confirmed defective clean case: R1 and R3 pass alone and R4 fails.
- A left-out security case with two own failures of arm A and one outside fault, where arm B caught nothing, passes R2 alone and fails R4.
- `TA` 1000, `TB` 1400, 40 re-ask tokens of arm A outside the defective case, one confirmed defective clean case with 100 tokens of arm A and 50 of arm B: line 3 is met in main, R1, R2 and R3 and not in R4.
- One failed check record gives `FAIL` `integrity`; no passing `after-last-call` record raises `NoVerdict`; one confirmed dismissed security finding gives `FAIL` `protection`.
- The same rows fed in another order give the same output, every returned list sorted (C5).
- `./artifacts/t4-red.md` and `./artifacts/t4-green.md` hold the failing and passing runs.

## Phase 3: Records

## Task 5: Describe the new files, pin purity and record the checks

Depends on: Task 4

Add to `F/README.md` one line per new file, add to `F/LEFT-OUT-RULES.md` a section with D1 to D10 (C3) and the limits of the computation, and create `F/tests/test_score_purity.py`: the three new modules import only the standard library names they need and modules of `ftd` that call no model, call no `open`, and use no `read_records`, `read_records_raw` or `write_records`; the model-name test is built from `tests/test_arm_a_purity.py` over the files this plan creates or changes. Save, each with `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. A failure is recorded and reported, not passed over. `make test` is not run: quote the coordinator's message.

Acceptance criteria:
- The purity test fails for a copy of a module with `import os` and for a copy that calls `formats.read_records`; the model-name test fails for a copy with a model name added.
- `README.md` names each new file, and each statement in the new `LEFT-OUT-RULES.md` section about a module is true of it, checked by running the module on made-up records; `./artifacts/t5-doc-checks.md` holds that run.
- `./artifacts/t5-all-tests.md`, `./artifacts/t5-lint.md`, `./artifacts/t5-verify-sync.md`, `./artifacts/t5-ruff.md` and `./artifacts/t5-make-test.md` hold the runs or the quoted message.
- `./artifacts/t5-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- `./artifacts/t5-red.md` is the saved failing run of the new test file.
