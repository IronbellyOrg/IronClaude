a4953a948db31cd28b5d04982f83eb11e5483f94
family duplicate-name, unwalked-blocks
defect: a repeated test or class name keeps one definition; tests inside for, while or match are not walked
search: grep -n -E 'BLOCKS|in tests|headers\[' .dev/eval-workspaces/exp-proof-checks/testdiff.py
before: line 7 BLOCKS lists if, try, with only; line 22 second definition goes to helpers; line 29 class header overwritten
coupled: tests/test_testdiff.py:62-65 expects helper_changed for an edit in one of two branches
after: BLOCKS lists for, while, match; repeated names keep every definition (testdiff.py key()); branch-edit test updated; all cases pass
