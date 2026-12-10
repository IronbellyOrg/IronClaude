f0c166b3a3ccc9261b2c7f85455ee5c010ca6e3b
## family register-evidence-accuracy
defect form: a criterion (b) row outcome, or a recorded recipe, that its cited source does not support (a source line marked UNVERIFIED cited as confirmed; a recipe whose escaping changes what it matches).
command 1: grep -n -F 'UNVERIFIED' src/superclaude/cli/observe/adapter.py src/superclaude/cli/observe/parse.py src/superclaude/cli/observe/view.py src/superclaude/cli/observe/export.py src/superclaude/cli/observe/questions.py src/superclaude/cli/observe/render.py src/superclaude/cli/observe/sanitize.py
before:
src/superclaude/cli/observe/adapter.py:61:    10.0  # seconds; UNVERIFIED until the first permitted live read measures it
src/superclaude/cli/observe/parse.py:410:# -- question rows (R2; keys seen on probe Runs only, UNVERIFIED for other Runs) -----------
src/superclaude/cli/observe/view.py:53:    'Human questions: source UNVERIFIED, 0 rows interpreted, not "no questions"'
src/superclaude/cli/observe/view.py:59:MESSAGES_CELL = "messages UNVERIFIED (not read)"
command 2: grep -n -F '\|' .dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md
before:
88: the :44 row recipe
coupled sites: record row :60 (line 104, adapter.py:61), record row :33 (line 83, parse.py:410 says keys are UNVERIFIED for other Runs, so "confirmed by code or docs" is not supported), record row :44 recipe (line 88). view.py:53 and :59 are on-screen UNVERIFIED wording for rows not cited as confirmed.
after:
(command 2: no hits)
82:| `:33` | Envelope and message row keys; `payload` JSON on the coordinator's own Run | 
88:| `:44` | Meaning of `result.count` | confirmed by code or docs | No count is derived f
104:| `:60` | Per-call timeout value | pending run | The value is 10 s and the code marks 
