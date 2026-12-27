e8302522763e9bcba5bada7b45f9ca2c61e8a14c

## family: duplicate-count
defect form: the number of planted scored cases summed twice in `ftd/result.py`
command: grep -n -F 'r["planted"] for r in records' .dev/eval-workspaces/exp-find-then-disprove/ftd/result.py
before: ftd/result.py:44, ftd/result.py:180
coupled sites: `_warnings` and `_rule`
after: one hit, in `render`
