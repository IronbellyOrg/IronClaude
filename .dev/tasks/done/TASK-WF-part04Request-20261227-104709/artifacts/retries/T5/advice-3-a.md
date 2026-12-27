model: claude-opus-5-6 family: claude rung: top launch: sonnet (ladder entry T1Model01; launched on the sonnet alias by the owner's order of 2026-12-26 22:03 UTC, relayed by the coordinator)
outcome: ready

| AC | why earlier attempts missed it | change to make |
|---|---|---|
| T5.AC1 | Not missed: the review marks it met (review-2.md:2). | Rewrite the test file exactly as in attempt-2.md:70-119. |
| T5.AC2 | The check list was picked by hand and nothing compared it with the rules text, so clauses went unchecked (review-2.md:12-16). The newest run was also saved under a second file name, not the one the criterion names (review-2.md:17). | The check script takes the new rules section apart clause by clause and fails if any word is left without a check. Save that run to `t5-doc-checks.md` itself. |
| T5.AC3 | Not missed: met (review-2.md:4). | Run the same commands again after the rewrite and record the sync-check failure again if it recurs. |
| T5.AC4 | Not missed: met (review-2.md:5). | Count again, because two sentences change. |
| T5.AC5 | Not missed: met (review-2.md:6). | Save a new failing run before writing the two documents. |

differs-by: the check run takes what it must cover from `LEFT-OUT-RULES.md` itself and fails on any uncovered word, instead of trusting a hand-written list of checks.

steps:

1. Create `F/tests/test_score_purity.py` from attempt-2.md:70-119, without the leading `+`. Save its failing run to `artifacts/t5-red.md`.

2. Restore the `README.md` lines from attempt-2.md:53-61 and the rules section from attempt-2.md:22-44.

3. Change only these two bullets in the rules section, because part of each cannot be checked by running a module:
   - ``- `count` and `verdict` do not check record formats; `ftd/formats.py` does.`` No caller that reads the records exists yet (attempt-2.md:54).
   - ``- A missing stand-in gives the word `incomplete`, as more than 3 stand-ins of arm B do.`` This replaces the half about what `SPEC.md` says, which is not about a module.

4. Restructure `/tmp/ic1671/impl6/doc_checks.py`. Keep its helpers and existing checks, but group them under the exact clause they prove:

```python
CLAIMS = [(clause, [(check_name, bool), ...]), ...]   # in document order
NOT_ABOUT_A_MODULE = [both "##" headings, the two-sentence intro line ("These are the decisions ... not owner rulings.")]

doc = (F / "LEFT-OUT-RULES.md").read_text()
left = doc[doc.index("## The pass rule and the catch test"):]
for text in NOT_ABOUT_A_MODULE:
    assert text in left, text
    left = left.replace(text, "", 1)
for clause, checks in CLAIMS:
    assert clause in left, clause
    left = left.replace(clause, "", 1)
    print(clause)
    say("has a check", bool(checks))
    for name, ok in checks:
        say(name, ok)
words = re.findall(r"\w+", re.sub(r"^- (D\d+: )?", "", left, flags=re.M))
say("every clause has a check, left over: " + " ".join(words), not words)
```

5. Use these clauses, copied verbatim from the file, one list entry each. A `|` separates entries.
   - **Decision 1 (which findings block):** "the blocking findings of a repeat are, for arm A, those graded `blocking`;" | "for arm B, those with outcome `kept`," | "or protected and graded `blocking`;" | "for B-today, those graded `blocking`" | "whose outcome is not `disproved`."
   - **Decision 2 (labels):** "a label names a finding by case, arm, repeat and finding id." | "`catch` and `dismissed-security` are one question," | "answered once per case and claim hash," | "across arms and repeats;" | "`clean-block` is answered the same way." | "Blocking findings of a clean case need a label in failed rows too," | "and any `yes` among them makes the case a confirmed defective one." | "Two answers for one key," | "a label that names no finding of the scored rows," | "and a label whose finding id names two claims in one row stop the count."
   - **Decision 3 (dismissed security findings):** "`E` counts cases." | "A dismissed security finding is one at an accepted place" | "of a planted security case" | "that is `disproved` or `unproven`," | "in any repeat," | "failed rows and left-out cases included." | "The case counts in `E` only when the reader answers `yes` to the defect question for such a finding."
   - **Decision 4 (token sums):** "the token sum of a counted case adds every entry of its rows' `calls`." | "`invalid_attempt_tokens` is not added."
   - **Decision 5 (stand-in for a timed-out call):** "in a counted case, a timed-out call with an unknown counter takes a stand-in:" | "the largest token sum" | "of a call of the same arm" | "and step," | "in a scored row," | "that did not time out," | "has all four counters" | "and was served by the requested model." | "Without one, line 3 is not met in a computation that counts that call." | "An unknown counter of a call that did not time out stops the count when its case is counted."
   - **Decision 6 (bad or missing rows):** "a row not marked scored is ignored." | "A missing row gives no verdict." | "A doubled row," | "a row of no scored case," | "or a row, label or check record of another study or root hash stops the count."
   - **Decision 7 (stored values):** "in a valid row, a stored `place_match`" | "(also the one under `b_today`)," | "`blocked`" | "or `outcome` that does not follow from the row's findings stops the count," | "as does an unprotected arm B finding without an outcome." | "`b_today.blocked` is not compared," | "and nothing is compared in a failed row."
   - **Decision 8 (pass-rule numbers):** "the pass rule's numbers are data (`passrule.RULE`)."
   - **Decision 9 (reason words):** "the reason word is `incomplete`, `protection` or `no signal` when only the lines for that word fail;" | "else the reason lists the failed lines." | "The verdict's reason starts with the first computation that fails, in the order main, R1, R2, R3, R4." | "A failed check record gives the reason `integrity` alone," | "before any row or label is read."
   - **Decision 10 (robustness checks R3 and R4):** "R3 and R4 remove only the tokens and stand-ins that the computation had added." | "A left-out case adds none," | "also when R2 counts it."
   - **Known limits:** "`count` and `verdict` do not check record formats;" | "`ftd/formats.py` does." | "In a failed arm B row, an unprotected finding with no stored outcome is not in the blocking set," | "so on a clean case it needs no label" | "and cannot show the case defective." | "No `catch` or `clean-block` label is asked for a finding that only B-today would count." | "An `unproven` one at an accepted place of a planted security case still needs its `dismissed-security` label." | "The B-today numbers are not computed yet." | "A missing stand-in gives the word `incomplete`," | "as more than 3 stand-ins of arm B do." | "A missing label or row gives no verdict;" | "the message names every missing row," | "but one missing label." | "`verdict` asks for a passing check record of the moment `after-last-call`." | "It does not ask for one of the other moments."

6. A check must fail if its clause were false. Where a clause names several things, check each one. Add these checks, which the current script lacks:
   - **Labels name four things:** on separate fresh studies, change the label's `case`, `arm`, `repeat` and `finding`. Each must raise `ScoreError`. Put the finding on a label for an unscored extra row too, which must also stop.
   - **One answer per case and claim:** a second claim, or the same claim in a second case, with no label gives `NoVerdict`. A `dismissed-security` label also answers a catch. Clean-case findings with only `no` answers leave the case not defective.
   - **Dismissed findings:** two on one case count 1 and two cases count 2. A non-security case, line 99, or outcome `kept` counts 0. Repeat 3 alone counts 1. A failed row counts.
   - **Stand-in conditions:** start with one timed-out unknown call in `p1` arm A repeat 1. Each case below adds a 500-token call that breaks exactly one condition, and the stand-in stays 10:
     - other arm: `call("review", tokens=500)` in a B row
     - other step: a timed-out `disprove` call in B, with a 500-token `find` call
     - unscored row
     - `timed_out=True` with known counters
     - `known=False` in a left-out `p2`

     For "largest", make the other two A calls 20 and 50 and expect 50.
   - **Line 3 itself:** in `baseline()`, set every arm A call to `served="other"`, then make `s1` A repeat 1 one timed-out unknown call. Assert line `3` is not met in `main` and is met in `R1`.
   - **Record study and root hash:** all six combinations of row, label and check record with study and root hash.
   - **Numbers are data:** for every key in `passrule.RULE`, one changed value must flip `met`.
     - Base numbers: `CA=0, CB=4, FA=0, FB=0, S=0, NS=4, E=0, TA=100, TB=100, L=0, standins_b=0, standin_missing=False`.
     - Changed values: `catch_margin` 5, `security_miss_max` -1, `security_cases_min` 5, `token_num` 1, `token_den` 4, `left_out_max` -1, `dismissed_max` -1, `catches_min` 5, `standin_max` -1.
     - For the two false-block numbers use `CA=4, FA=2, FB=1` and set each to 3.
     - Assert both base sets pass under the unchanged `RULE`, and that the loop covered every key.
   - **Order of computations:** copy the study setups of the tests at `F/tests/test_verdict.py:104-122` and `:141-171`. Assert the reason starts with `R1: `, `R2: `, `R3: ` and `R4: ` respectively. In the R2 setup R4 also fails, which shows the order.
   - **Robustness checks and stand-ins:** `baseline(clean("c1"), a_catches=True)`, `find("c1","A")`, and replace `c1` B repeat 1's first call with a timed-out unknown `find`. `standins_b` is 1 in `main` and 0 in R3 and R4. `TA` drops by 30 in both.
   - **Record formats:** delete `started` from one row. `formats.validate` raises `FormatError`, while `count` and `verdict` still return.
   - **B-today:** the `numbers` with an `unproven` blocking arm B finding equal those without it, and hold only the 12 pass-rule names. With `answer=None` it needs no label on a planted case or on a clean case.
   - **Failed arm B row:** add a `yes` label to the unprotected finding and assert `defective` is still empty.
   - **4 stand-ins of arm B:** `passrule.compute` gives `incomplete`.
   - **Check moments:** without `after-last-call`, `verdict` raises `NoVerdict`.

7. Save the run over the old file. The capture command replaces an existing output file (`src/superclaude/cli/evidence/cli.py:290`). Use the same `--owner` as the other runs:
   `superclaude evidence capture --kind command --out <package>/artifacts/t5-doc-checks.md --owner <owner> -- env PYTHONDONTWRITEBYTECODE=1 uv run python /tmp/ic1671/impl6/doc_checks.py`
   Confirm it ends with the "every clause has a check" line marked `ok` and has no `FAIL`. Leave `t5-doc-checks-2.md` in place.

8. Run the tests, lint, sync check, ruff and line count again and save them to their named files. Quote the coordinator's message for `make test`.

9. Not verified: I ran nothing, so the new checks are untested. If one fails, narrow the sentence and its clause entry to what the code does. Do not change the three modules.
