64b1f59736c0ff8611716c04fad910ce0e68307d
family=pooled-pair-count
defect: a figure pooled over s0, holdout and s1k is called a count of pairs, but s1k repeats the s0 pairs
search: grep -n 'answered pairs\|pair answered\|against ' .dev/issues/1104/research/run.py
before: run.py:1741 (per-set table, distinct pairs within one set, correct as is), 1812, 1814 (arm_sentence), 1895 (winner sentence)
coupled: recommendation() in run.py (needs the one-line definition); tests/skills/test_issue_research_runner.py:1464,1471,1478 (expected strings)
