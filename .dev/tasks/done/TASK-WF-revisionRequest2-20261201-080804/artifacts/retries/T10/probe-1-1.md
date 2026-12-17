0332e28d821dd9f16e21301b83405df52396f266
family register-row-missing: defect form: a register row S-nnn cited in the summary or a gap section does not exist, or a 2026-12-02 read time that the text states for a source is not held by that source's read-time cell
command: awk over the sections summary, gap-13, gap-14, gap-16 and gap-17 listing each cited S-nn and checking that a row starting with "| S-nn |" exists (ROW-MISSING); per pair (row, time) an awk check that field 8 of the row holds the time (TIME-MISSING), read-only, run from the fixer's shell
before: ROW-MISSING S-269; seven pairs TIME-MISSING (S-265, S-62, S-61, S-208) and two pairs ROW-MISSING (S-269)
coupled sites: the feed records of the five register rows (S-61, S-62, S-208, S-265, S-269); the rows and times of the unowned: register records that Task 10's text does not cite stay for Task 11
--- before-output (run at 2026-12-02T03:37:25Z from the fixer's report on the reviewed tree r1-1) ---
ROW-MISSING S-269; TIME-MISSING x7; ROW-MISSING x2 (S-269 pairs)
after: no ROW-MISSING or TIME-MISSING line

family slot-label-count and search-statement-no-time (F2.1, F4.1): defect form: the grep -c 'slot: S' check counts 22 because four log lines of the end section quote the label, and the K IDs bullet gives no read time
command: grep -c over the draft with the anchored pattern; re-run of the two K greps at 2026-12-02T03:28:11Z
before: 22 (unanchored), K bullet without read time
coupled sites: the end section log lines at 2905, 2906, 2911 and 2912, which Task 11 rewords when it rebuilds the log (queue record names them)
--- before-output: 22 ---
after: the summary bullet defines the check as the anchored pattern (count 18, total 18) and says the unanchored count is not the check; the K bullet carries 2026-12-02T03:28:11Z; F2.1 itself stays open for the end section lines
