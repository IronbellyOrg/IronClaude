model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: no verified spawn path for a GPT T1 model (ladder entry T1Model02; launched on the sonnet alias by the owner's order of 2026-12-26 22:03 UTC, relayed by the coordinator)
outcome: ready
| AC | why earlier attempts missed it | change to make |
|---|---|---|
| T5.AC1 | Not missed: it was met (review-2.md:2). | Put the same test file back and keep the three bad-copy assertions. |
| T5.AC2 | The checks were cases picked by hand, so parts of sentences had none, and the named file kept the old 18-check run (review-2.md:12-17). Two sentences also claim more than the code does, and one-sided checks cannot show that. "Two answers for one key ... stop the count" (attempt-2.md:27) is wrong for two equal answers (`.dev/eval-workspaces/exp-find-then-disprove/ftd/catch.py:59`). "`outcome` that does not follow" (attempt-2.md:32) is wider than the code, which only asks whether it says `blocks` (`.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:94-95`). | Build the check list from the section's own text, fail on any uncovered word, narrow those two sentences and save the run as `t5-doc-checks.md`. |
| T5.AC3 | Not missed: it was met (review-2.md:4). | Rerun after the final edits. The sync check failure stays recorded as a failure. |
| T5.AC4 | Not missed: it was met (review-2.md:5). | Recount after the final edits. |
| T5.AC5 | Not missed: it was met (review-2.md:6). | Save the failing run again, before editing the two documents. |

differs-by: the list of checks comes from the text of the new rules section, cut into pieces that must add up to the whole section, instead of from cases the implementer chose.

steps:
1. Recreate `F/tests/test_score_purity.py` from the added lines at attempt-2.md:71-119. Change one thing at attempt-2.md:118: use `[1]` instead of `[-1]`. With `[-1]`, a missing new section makes the test read the whole file, where older decision bullets can satisfy it.
2. Before touching the two documents, run that test file and save the failing run to `./artifacts/t5-red.md`, overwriting the old one.
3. Put back the README lines (attempt-2.md:53-61) and the rules section (attempt-2.md:21-44).
4. In the second decision, about reader labels (attempt-2.md:27), write "Two different answers for one key".
5. Replace the seventh decision, about stored values (attempt-2.md:32), with: "D7: in a valid row, the count stops when a stored `place_match` (also the one under `b_today`) or `blocked` does not follow from the row's findings, when `outcome` is `blocks` with no blocking finding or another word with one, and when an unprotected arm B finding has no outcome. Which other word `outcome` holds is not checked. `b_today.blocked` is not compared, and nothing is compared in a failed row."
6. At the end of the fourth decision, about token sums (attempt-2.md:29), add: "R1 leaves out arm A's stand-ins and the tokens of its second asks." The code does both (`.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:196` and `:209`), so "adds every entry" alone is too wide for that computation.
7. Rewrite `/tmp/ic1671/impl6/doc_checks.py` around one ordered list of `(exact piece of text, check function or None)`. Reuse the old check bodies. At the start, read the section and require the pieces to equal it exactly:
   ```python
   text = (F / "LEFT-OUT-RULES.md").read_text().split("## The pass rule and the catch test")[1]
   plain = " ".join(re.sub(r"^(## .*|- (D\d+: )?)", "", line) for line in text.splitlines())
   assert " ".join(plain.split()) == " ".join(piece for piece, _ in CHECKS)
   ```
8. Cut the pieces so that each names one condition, or give its function one comparison per condition. Each comparison runs the module with the condition and without it, and asserts both results.
9. Use `None` only for text that says nothing about module behaviour: the approval sentences at the top, and what SPEC.md says about the word `incomplete`. Print `skip` with that text. For every other piece print `ok` or `FAIL` followed by the piece itself, so the saved run shows which words each check covers.
10. Cover these, which the review named as unchecked (review-2.md:13-16):
    - **Record formats:** give `count` and `verdict` a record that the format check would reject, and see that neither stops.
    - **B-today numbers:** the returned number names are exactly the pass-rule inputs, and a finding only B-today counts changes none of them.
    - **Stand-in for a timed-out call:** one comparison each for largest, same arm, same step, scored row, not timed out, all four counters and served by the requested model. Put the call with a missing counter in a left-out case, or the count stops.
    - **Pass-rule numbers being data:** for every key of `passrule.RULE`, changing that number changes the result for an input at its limit.
11. Also cover both halves of each "or" elsewhere. For "another study or root hash", that means rows, labels and check records, each with each field. For the two narrowed sentences, show that two equal answers do not stop, and that `cannot-verify` in place of `does not block` does not stop.
12. If a piece fails, narrow that sentence to what the run shows, then run again. Do not change the three modules.
13. Run `/tmp/ic1671/impl6/t5-runs.sh`. It already writes the check run to `./artifacts/t5-doc-checks.md` and saves the test, lint, sync and ruff runs, so do not create a `-2` file.
14. Keep `./artifacts/t5-make-test.md` as it is. Recount into `./artifacts/t5-counts.md`, with the scope check.
15. Known limit: matching the pieces to the section proves that every word has a check assigned, not that the check is strong enough. Read the printed list once, piece against function, before handing over. I ran nothing, because this adviser has no shell.
