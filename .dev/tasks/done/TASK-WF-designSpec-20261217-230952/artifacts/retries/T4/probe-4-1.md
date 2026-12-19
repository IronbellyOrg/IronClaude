890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Probe for the failing review r4-1 (review-4.md); written before the brief run.

family t8-crosscheck-reason
defect form: a sentence in the section 6 cross-check that names a reason for the gap between the two T8 totals which the figures printed beside it rule out (0 asks not reported cannot explain 87 against 57)
command: grep -n -F -e "why the two totals differ" .dev/issues/1298/coverage/summary.md .dev/issues/1298/coverage/summary.py
before: summary.md:150 and summary.py:416 (the sentence "The full-source basis above also measures the 0 detector-form asks the sweep does not report, which is why the two totals differ")
coupled sites: the T8 table rows of summary.md:143-146 and the cross-check numbers `tn_det`, `tf_det` computed in summary.py above line 416; the sentence about attempt 3 in the same paragraph (53 + 4 = 57)
after: 0 hits for the typed sentence in summary.md and summary.py; summary.py:426 now builds the reason from `gap`, `fd` and `tf_det`, and an assert ties it to the totals (summary.md:150 reads "differ by 30 (87 - 57) because of the text basis ... flags 47 ... flags 17 (47 - 17 = 30)")

family slice-scan-count
defect form: a count of `[:8]` uses printed as "id displays" that also counts the checker's own string literals
command: grep -n -F -e "[:8]" .dev/issues/1298/coverage/summary.md .dev/issues/1298/coverage/summary.py
before: summary.md:212 ("15 uses"); summary.py:119, :124, :232, :273, :300, :317, :323, :324, :334, :416 (id displays) and summary.py:514, :517, :518 (the checker's own strings)
coupled sites: the scan block of summary.py (lines 509-519) that builds `cut_lines` and `id_uses`; the section 10.2 sentence of summary.md:212
after: summary.md has no `[:8]` text; the summary.py hits are summary.py:121, :126, :234, :275, :302, :319, :325, :326, :336 and :426, all id displays; the scan now reads both scripts through `ast`, and summary.md:212 states 12 slices with a numeric bound
