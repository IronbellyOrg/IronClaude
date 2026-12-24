# Refactoring plan for the merged review (second pass)

Base: variant-2-original.md. Output: `../merged-review.md`. One table: id, grade, claim, evidence, fix.

- S-01 Blocking (Decision): Task 1 criterion 3 expects two asks for Write, person reply, Bash ask; only the Bash ask remains (X-001). State the result per order.
- S-02 Blocking (Decision): the combined check reads `git log origin/integration`, not the tested commit (X-002). Prove it from the tested commit's history.
- S-03 Blocking (Decision): a late read's last line is an empty numbered line, so "last line is the trailer" can reject real reads (U-001). Say last non-blank line; add the empty line to the test shape.
- S-04 Blocking (Decision): `(Bash completed with no output)` counts as an answer (U-002). Treat it as empty; test it for an ask and a resume.
- S-05 Blocking (Decision): a late check reply may answer an ask sent after the reply arrived but before the notice (U-004). Use the asks waiting when the job's own start result arrived.
- S-06 Blocking (Decision): same-words suppression keeps a really answered question open (U-005). Drop it; a local scan of 66 asks that returned an answer and 46 later check results with a reply found none delivered twice; state that as a limit.
- S-07 Blocking (Missing): `has_human_reply` still counts a notice, so backward reading can stop before an open question file (U-006). Use `_ends_exchange` there, with a test.
- S-08 Blocking (Missing): a background ask that times out ends in failure, its id is never noted, so a later resume answers nothing (INV-001). Take the id from any whole read of that ask's output, whatever the exit code; test it.
- S-09 Medium: no test for a running job or an empty-file placeholder (U-003).
- S-10 Medium: name the reverse-order limits of the ledger: printed copy read first, and a question file and its shell ask split across reads (U-007, INV-004).
- S-11 Medium: the dropped repeat guard rests on a log scan; record one live observation if a free one is available (INV-002).
- S-12 Medium: the two-question test must send the second question between the job's start result and its notice, and a check started before the question is a limit (INV-003).

Verdict of the merged card: FAIL (8 Blocking, 4 Medium).
