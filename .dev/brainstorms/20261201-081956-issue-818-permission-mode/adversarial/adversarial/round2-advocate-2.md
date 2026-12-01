# Round 2, advocate for Variant 2 (sonnet refactorer): rebuttals

Re-read 2026-12-01, read-only: `docs/designs/issue-watcher-setup.md:623-629, 642, 647, 674`; `docs/designs/issue-watcher.md:865`; `src/superclaude/cli/issue_watch/first_run.py:3-22, 158-227`; the three variants, diff-analysis, all Round 1 files and round2-advocate-1.md.

## Response to criticisms

1. **Process args and env are primary evidence though unverified.** Steelman: a record that ranks `ps` output first can print `default` when the session was really in bypass, because `permissions.defaultMode` and `--settings` files are invisible to it. Conceded, as in Round 1. V2's record must say: `ps` argv showing a bypass flag proves bypass at launch; it never proves `default`; the in-session indicator is the only source that can, and `unobserved` and `conflict` are valid outcomes. I also drop the env read: advocate 1 is right that it holds tokens and adds nothing, since both knobs land on argv (`ccsession:159-165`).
2. **Thin record fields.** Conceded. Adopt V3's metadata: session id, timezone timestamp, evidence reference, acceptance reference, hand launch versus poll launch, plus verdict `default`, `bypass (at launch)`, `conflict`, `unobserved`. My "no new schema" strength was cheap, not correct. These are columns of the table I already put in the live-test record, so no new file.
3. **D-2 misreads line 627.** Conceded. Line 627 (long line, grep-confirmed) says the first session is the claim, so the 2026-11-14 acceptance covers the first test claim only. D-2 should ask whether acceptance extends to later claims and to the worker, not whether it covers the claim.
4. **R-1 retry count.** Conceded: `retry_argv` is 14 elements (`launch.py:169-182`), 12 plus two. Fix: R-1 says "launch_argv stays 12, retry_argv stays 14, both unchanged".
5. **R13/R18, `issue-watcher.md:865`, R19.** Conceded in full; V2's file table was wrong. Lines 642 and 647 lean on "the permission mode" as a mitigation, and 865 still reads "before a second approver" (grep-confirmed). My AC-4 grep only covered `setup.md`, so it would pass while the twin survives. Adopt V1's R-8 to R-10: rewrite R13 and R18 to say the mode is unread, re-key FU-6 at both `setup.md:674` and `issue-watcher.md:865` to "after #722", and add R19 so a drop does not read as "risk gone". This also answers my own RK-4 properly.
6. **Advocate 1's Round 2 merge position.** Steelman: V1 withdrew R-11, M3 and the precedence bug, and its verdict rule (bypass proves at launch, default only by in-session observation, otherwise conflict or unobserved, both blocking) is the best evidence frame on the table. I accept it. Where I still differ: its "unobserved blocks with no exception" is a gate, and it should be an owner decision text, not a requirement (see Merge position). Its claim that V2's scope charge "lands partly" is fair; the scope I defended was code, not docs.

## Updated assessment

- **V1:** strongest on doc consistency (R13/R18, R19, FU-6 twin), and now honest after withdrawing R-11. Its M1 to M5 table is heavier than a human test needs; keep the rows, not the numbering.
- **V3:** wins evidence discipline (X-001, X-002, C-004) outright. Its flag (C-001) stays rejected: it fires on every generated file and N4 below adds that it never reaches the automatic path's report. Its 15-row matrix is worth keeping only as T-12 to T-15 (manual live-test rows).
- **V2:** the minimal-change spine (drop, no code, T10 pin untouched) survives; its evidence and record sections are superseded by the merged rule.

## New evidence

- **N-A (confirms advocate 1's N1, independently).** `first_run.py:3, 16-17, 158-166, 206-208` sets `enabled: true` after six mechanical steps; none reads a mode, a live-test record or an acceptance. The gate is open (`launch.py:49`). So any runbook-only enable condition binds the hand path (section 8.6) and not the Coder-template path.
- **N-B.** `setup.md:623` says "threat T10" pins the argv. That is true of argv only; it says nothing about the mode, so the T10 citation in the sentence is itself part of the false comfort and should go when 623 is rewritten.
- **N-C.** `first-run.txt` (`first_run.py:16-20`) is the automatic path's only output. A residual-risk row (R19) is the only artifact both paths share; a `check-config` warning is not.

## Merge position

- **C-001/C-002:** DROP the count rule; no `src/` or `tests/` change. Drop is deletion at `setup.md:629`, `setup.md:674` re-key, and `issue-watcher.md:865` re-key.
- **C-003/C-004:** advocate 1's verdict rule, with V3's row metadata. Record is written only by the owner in the live test. No env reads.
- **C-005:** union of V2 (623, 628, 629, 674), V1 (R13, R18, R19, `issue-watcher.md:865`) and V3 (623 rewritten, T-15 wording).
- **C-006 (enable gate):** no new runbook requirement. One pointer sentence in 14.2 tying section 8.6 to the verdict rule and lines 626-627, and one owner decision: the automatic path enables with no mode verdict (N-A). Options: accept in writing in R19, or file a separate code issue for `first_run` to check the record. Not code in #818. This matches advocate 1's revised position; I no longer say "no gate" but "no new enforcement".
- **S-001 (layout):** one evidence table with file:line (V1's F-rows merged with V3's E-rows, my seed-check as a column), requirements numbered once, V3 T-12 to T-15 as the manual matrix, T-1 to T-11 removed with the flag. Low stakes; do not spend a round on it.
- **C-007 (delivery route):** fold into #823 as the default (#813 precedent), with one exception: rewrite of line 623, R13/R18 and the false "T10 keeps a human in the loop" claim should not wait, because production claims can launch now with the gate open. Therefore: ship the 623/R13/R18/R19 honesty fixes under #818 as a docs-only PR; leave the FU-6 re-key, the drop and the live-test record template to #823 with the observation. If the owner prefers one route, choose #818 for all of it, since the edit is four to six lines plus one table row and #823's live observation stays pending either way (V3 R-6). Owner decision D-3.
- **D-2 reworded:** does the 2026-11-14 acceptance extend to later claims and to the worker? Default no (line 627).
