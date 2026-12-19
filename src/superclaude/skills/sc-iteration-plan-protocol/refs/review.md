# Wave 9: The plan review

One fresh reviewer checks the plan, with its write plan, against live GitHub. The worker loop is the section `The worker loop` of `refs/cards.md`. Run `live` and `plan-writes` first (`refs/approve.md`): the reviewed text includes the write plan.

1. `prepare qa --target plan`: makes the live reads (`qa/live/plan/`), the candidate `qa/candidate-r1.md`, the report stub `qa/plan-r1.md` and the prompt `prompts/qa-plan-r1.md`.
2. Start one `iterplan-worker` on the prompt. It fills the verdict (`PASS` or `FAIL`), what it checked and its findings. Each finding has an id, a grade (`blocking` or `minor`), a quote that stands word for word in the candidate, a claim and evidence.
3. `check qa --target plan`: checks the shape, that every quote is in the candidate, that nothing outside the fill markers changed and that the plan did not change since `prepare qa`. A `PASS` ends wave 9. A `FAIL` exits 1 and lists the count of blocking findings.

A blocking finding is answered by a ruling or a rebuild. When the plan changed, `prepare qa --target plan --recheck` makes the one re-check round (`qa/plan-r2.md`) with a new fresh reviewer, then `check qa` again. There is no third round.

A blocking finding still open after the re-check makes `brief` and `ruling approve` refuse with `E-ITER-REVIEW-BLOCKING` and one `DECISION NEEDED:` line: only the approver decides. Changing the plan starts a new review with `prepare qa`.

The links have no review of their own.
