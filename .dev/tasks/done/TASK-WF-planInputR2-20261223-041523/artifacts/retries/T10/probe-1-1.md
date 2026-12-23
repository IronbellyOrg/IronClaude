64b1f59736c0ff8611716c04fad910ce0e68307d
family=per-pair-outcome
defect: a pair's word-list outcome is looked up by target number, and pairs share targets
search: grep -n '"lost"' .dev/issues/1104/research/run.py .dev/issues/1104/research/score.py
before: run.py:1679 (_cell); score.py retention() "lost" list of targets; run.py render_report retention table
coupled: score.py pair_row; the retention table
after: _cell reads pair["kept"] set by score.py pair_row; "lost" lists {new, target}

family=blocker-partial
defect: the report words a partly or never run arm as if it ran
search: grep -n 'did not run\|were run\|def blocker_lines' .dev/issues/1104/research/run.py
before: run.py blocker_lines (finished == 0 over all deciding sets only); the Background line ("were run")
coupled: render_report headline "The comparison is not complete"
after: blocker_lines names every deciding set with finished < pairs; Background says "were to be compared"

family=recommendation
defect: the no-winner branch gives no recall, cost or next experiment
search: grep -n 'No arm passed' .dev/issues/1104/research/run.py
before: run.py recommendation() no-winner return
coupled: none
after: run.py _no_winner lists each candidate's found count and input tokens and names a next experiment

family=verify-completeness
defect: completeness looks at absent files only
search: grep -n 'incomplete\|missing' .dev/issues/1104/research/run.py
before: run.py cmd_verify reads fresh["incomplete"] only
coupled: score.py rows[].records (status counts)
after: cmd_verify also reports rows[].records statuses other than ok, invalid, missing

family=verify-body-scan
defect: code files are left out of the issue-text comparison
search: grep -n "suffix != \".py\"" .dev/issues/1104/research/run.py
before: run.py body_copies
coupled: none
after: no suffix filter; no hit on the real research files
