a4953a948db31cd28b5d04982f83eb11e5483f94
family omitted-field
defect: a part of a non-test statement is left out of what is compared
search: grep -n -E 'label|header =' .dev/eval-workspaces/exp-proof-checks/testdiff.py
before: line 30 class line without type_params; line 39 handler label without its as name; line 41 case label
coupled: testdiff.py:53 docstring states the claim
after: class line includes type_params; handler label includes the as name
