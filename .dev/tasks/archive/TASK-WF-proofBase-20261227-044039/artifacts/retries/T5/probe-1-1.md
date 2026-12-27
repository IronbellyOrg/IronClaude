a4953a948db31cd28b5d04982f83eb11e5483f94
family new-test-class, methods-outside-test-classes, sorted-helpers
search: grep -n 'ClassDef' testdiff.py ; grep -n 'sorted' testdiff.py
20:            elif isinstance(node, ast.ClassDef):
after: every class is opened, no sorting
