ae4527ad0993f0ae0620855d46651a03c3330529
family: stale-citation-rewritten-to-wrong-line (failing review r1-1, finding F1.1)
defect form: a citation this task wrote or rewrote in a "written as ..." note that names a line which does not hold what the row says, or a claim about the old line ("is now blank") that the 2026-12-15 tree contradicts.
search command: grep -nE 'written as' .dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/issue-1386/findings-ledger.md
before-output (one site per line: row, new number, live text; read with awk NR on the cited file):
- B1 test_worker_contract.py:143, :1108, :3860 to :3875 (written as :89, :1045, :3757 to :3772): live lines hold the list sentence, "/sc:post-release", and the two post-release audit rows (correct)
- M1 skill/SKILL.md:99 (written as :98): live :99 is a STOP bullet, the first helper call is :86; :98 was blank on 2026-12-15 too (the finding)
- M6 release-procedure.md:254 and :260, test_release_procedure.py:350-354 (correct)
- M8 test_worker_contract.py:3860 (correct)
- N3 CHANGELOG.md:39 (correct)
- extra-rows.md R1 test_worker_contract.py:3863 (correct)
coupled sites: the "Refreshed 2026-12-16" paragraph under the header, which names M1 among the rows whose citations were corrected; and section 1 of t9-citations.log, which shows the live lines.

family: count-in-bytes-called-characters (failing review r1-1, finding F1.2)
defect form: a count of characters taken with awk length() or wc -c, which counts bytes of UTF-8 text, written as characters.
search command: grep -nE '[0-9][0-9,]* characters' .dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/issue-1386/findings-ledger.md
before-output: M8 row, "one long line of 1,820 characters remains" (mine; the line has 1,814 characters and 1,820 bytes). The same row's "The 2,301-character paragraph is gone" is the original text of the row and names a paragraph that no longer exists, so it is left. t9-citations.log line 26 "1820 characters" (mine).
coupled sites: t9-citations.log section 1 line about SKILL.md:134.
