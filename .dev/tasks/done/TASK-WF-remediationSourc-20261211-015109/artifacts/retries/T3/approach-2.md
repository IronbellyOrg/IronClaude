6b05aad5d15a8dc49f665e42ed0705a7f39acf01
Implementer claims (attempt 2, after one fix pass):
- Built orca_tab_prune in ccsession: a stamp file .pruned throttles it to once per 10 minutes, one find|sed lists transcript ids, one find -exec awk reads every tab file's first line, one awk finds dead ids, one rm removes them.
- Chose a "cannot tell" guard (`[ -s "$ids" ]`) so a failed or empty listing never deletes every tab file; I treated an empty listing as a failed one.
- Fix pass replaced the per-file rm loops (T3 and T2) with array collection and one rm each.
- I believed T3.AC1 met by the awk dead-id test, T3.AC2 by the stamp check and touch, T3.AC3 by the fixed process count (sandbox: 1500 tabs, 700 folders, 0.08 s).
- Known gap I did not see: the empty-listing guard also keeps dead files when the projects folder is readable but holds no transcript.
