a4953a948db31cd28b5d04982f83eb11e5483f94
family=read-guard-bypass
form: the guard inspects a different text or field set than gh sends
search: grep -n -E "re\.sub|operationName|\"#\"" .dev/eval-workspaces/exp-readiness-verdict/collect.py
before: one hit (re.sub stripping comments)
coupled: _is_read, test_collect.py refused cases
after: no re.sub; "#" refused; field keys from a fixed set
