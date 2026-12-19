# Round 2.5 forced round: advocate for Variant 1

All cited lines re-Read (gh_read.py:81-93, iterclick.py:934-951, 1008-1011, 1613-1620, state.py:200-201, 770-791, clickup_api.py:36, 216-219, 246-253, page 499/843/1062, refs/read.md:35). Planning copy sha256 checked now: `c81721a4...`, equal to the tracked copy.

| INV | true? | final grade | one-line reason |
|---|---|---|---|
| 006 | Yes | BLOCKING (Decision) | Task 7's quoted wording for 499/843 ("a 429 on a read is waited for... any other failure stops at once") is false for a GitHub read (three tries on any failure, never a stop); R-3 says make 499 and 843 true, so the wording itself must change. |
| 007 | Yes, literally | Medium | An exit-3 stop writes `record.md`, `state.json`, `result.md` and the contract; but the page's "write" means ClickUp writes, and no check or number rests on the clause. Fold into the 006 edit. |
| 012 | Yes | Medium | Flaw in the proposed C-002 repair wording (nested join at iterclick.py:2342, two-step chain at state.py:776-791), not in the plan; Task 2's own check "passes on the current driver" forces the fix. |
| 015 | Yes | Medium | Name-based alias following would report `.git` (state.py:200-201); same repair-wording gap, same reason. |
| 020 | Yes | Medium | refs/read.md:35 says a wait and one retry happened; the code raises at once when the wait is over 60 s. Not in R-4's audit scope (source.md:19) and not found by the verification, so no named deliverable is missing. |
| 001 | Yes | Medium | Task 8 copies with no pre-check, but the planning copy is identical to the tracked twin today (nothing unrecoverable), and the write is the declared one. |

## Repairs

- Task 7: drop "(ClickUp or GitHub)" at page 499 (copy 501). Write "a ClickUp read did not finish (a 429 is waited for and retried once; any other failure stops at once); a failed GitHub read is never a stop". Use "a ClickUp read" at 843 (845).
- Task 7: change ", nothing written" to ", nothing written to ClickUp" at 499 (501).
- Task 7: add page 1062 (copy 1064) with the same rewording (C-001); widen the diff rule to include it.
- Task 7 acceptance: `rg 'ClickUp or GitHub'` finds nothing in both files; `rg 'nothing written'` at 499 shows "to ClickUp".
- Task 2 scan: each path reported once as its longest chain; a use that joins nothing is not reported. A name is followed only inside the function where it is assigned from the folder variable. Table `iterclick.py: handoff/features/*`, `state.py: clickup/return-contract.yaml`. Add passing cases for the two-step state.py chain and for an unrelated `folder / ".git"`.
- Task 8: before the `cp`, require the planning copy's sha256 to be `c81721a4...`; otherwise stop and write the question into the result file.
- Task 4: add `refs/read.md` to the reading list. If line 35 is false, Task 5 rewords it with no number (the wait ClickUp asked for was too long, or the one retry did not get past it).
