6b05aad5d15a8dc49f665e42ed0705a7f39acf01
family: empty-listing-guard
defect form: the prune decides "cannot tell" from whether the transcript id list is empty (a -s test on the ids file), so a readable projects folder with no transcript keeps old dead tab files, against T3.AC1
search command: grep -n -F -e '[ -s "$ids" ]' -- src/superclaude/skills/ccsession-tag/ccsession
before:
758:  if [ -s "$ids" ]; then
coupled sites: the listing line in orca_tab_prune (find ... | sed ... || true, exit status discarded); no other emptiness test on a listing exists
after:
(no hits)
