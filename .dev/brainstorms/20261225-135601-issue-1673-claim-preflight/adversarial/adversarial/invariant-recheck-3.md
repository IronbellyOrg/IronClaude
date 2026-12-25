# Third re-check: the four fixes from the second re-check

Words used here: "T" is the claim moment. "Side B" is the new script. A "hold" is the answer "needs a look". "Section" refers to `merged-output.md`.

| ID | Status | Proof or what is missing |
|----|--------|--------------------------|
| C2-001 | CLOSED | Section 6: "Whether a good start is refused is decided only by side B's answer" and "it never turns \"claim\" or \"needs a look\" into a refusal". The D6 test now says "open at T" and "the same case answered \"claim\" or \"needs a look\" is not refused". |
| C2-002 | OPEN (medium) | Section 2.4 now holds the rule: a merged pull request on an `issue-<N>` branch that fails the three conditions "gives \"needs a look\", whatever its text or cross-reference says". The ordered answer list below it was not changed: step 6 still says only "a merged pull request known only by its branch name", and step 7 says "Otherwise: claim". A pull request with "part of #N", or with a closing word on a reopened issue, is not known by branch name alone, so the ordered list answers "claim". D5 accepts "the answer order of 2.4 holds" and has no test for this case. Closing rule: step 6 reads "a merged pull request whose branch carries `issue-<N>` and that did not give close as fixed". |
| C2-003 | CLOSED | Section 2.6: "the reading step is skipped, the plan, the claim list and any trial labels are hashed, every pass line is marked \"not measured\", and all later deliverables are closed". |
| C2-004 | CLOSED | Section 6, time per case: "one read for each pull request the timeline cross-references (its text, state and last edit time)". |

## New high-severity contradictions

None found.

Checked, against the whole specification:

- The refusal definition and the "finished an already open pull request" mark, against section 6 (definitions, pass line 3, report list), section 9 point 6 and the D6 tests.
- The new merged-branch exception, against section 2.4 (cover rules, merged rule, answer order) and the D5 tests. The one mismatch is the open C2-002 above. It changes only "claim" against "needs a look", so it adds no catch and no refusal. It can matter only through the hold limit (pass line 5), and the exception sentence itself states the intended answer.
- The no-passing-reader path, against section 5 (early stop hashes), D4 (accept list and early stop) and pass line 1.
- The added timing reads, against D2, D7, the round 1 collection list in section 2.7 and pass line 4.

Verdict: FAIL (C2-002)
