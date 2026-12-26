# Coordinator order for Task 4 (after `T4: halt review=5 reason=ladder-end`)

This file stands beside the Task 4 lines of `progress.md`. The order asked for a record in `progress.md` itself; the archive helper of the implement skill (`scripts/archive_workspace.py`, function `_parse_ledger`) refuses any ledger line outside its grammar ("unparseable ledger line"), and the grammar has no note line, so the record is here and `progress.md` keeps only grammar lines.

- Order: fix-then-one-review. A fix ordered by the coordinator, not a Ruling.
- Message: the coordinator's answer to msg_39da13641c78 (issue 919, Task 4 halted at the end of its ladder), sent 06:08 UTC on 2026-12-26, carried by Task task_f3df2e38254a, Dispatch ctx_3867b0dbef5b.
- Authority quoted by the coordinator: the owner's words in chat on 2026-12-14, "surgical remediation is always approved there's no need to ever ask me unless the remediation has serious downstream consequences" and "once validated, and always validate".
- Steps ordered: (1) add the rows and entries for the two places of review 5 (swarm wizard SKILL.md line 191 with the row for line 197; post-release SKILL.md lines 97 and 399); (2) search all 19 skill folders of Task 4 mechanically for the same family of place, add what the search finds, and save the search command and its output in the places ledger; (3) run one fresh review of Task 4.
- Branches ordered: compliant review: Task 4 is complete in the normal way, go on to Tasks 5 and 6. A missed place or any other blocking finding: stop, change nothing more, send the coordinator the finding with the review file path; no follow-up made of it.
- Nothing is committed or pushed before the report to the coordinator at the end of the build.

What was done under the order: entries P-130 and P-131 added; `artifacts/t4-family-search.py` run over the 19 folders (300 hits, 154 without a ledger row before the fix, 0 after); dispositions in `artifacts/t4-dispositions-r6.tsv`; command and output at the end of `artifacts/places-ledger.md`; the one review is `review-5.md` re-run as r5-2 with the saved prompt `prompt-5-2.md`.
