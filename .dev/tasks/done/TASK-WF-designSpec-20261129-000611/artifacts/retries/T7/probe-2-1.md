54b0fa4ad938bd1c9a4926d2c4b5d6cde4e376c9
family: expected-result-contradicts-source (an expected result in the proposed test matrix, or a sentence about what a script step does, that the script's own code contradicts)
command: grep -n -F -e '`check`' .dev/research/spec-panel-variants-877/findings.md
coupled sites: every matrix row and every sentence that states what `check` does or reports.
before (line numbers): 21 51 57 110 111 112 113 114 115 
after (line numbers): 21 51 57 110 111 112 113 114 115 
after-note: rows 110, 112, 113, 114, 115 were read against stoprule.py (check tamper test at :1723-1724 covers a wrong sentinel count and a missing sentinel; no other row states that check compares a plan); only row 111 was edited.
