bcc8f8f32b58abe114cc8347907ab7dad25389ef
family: phase-enum-widened
defect form: the package phase enum accepts null, a value the spec (source.md section 3.2 line 118) does not list.
command: grep -n -E -e '"phase"|phase.*None|"phase":' -- src/superclaude/contracts/progress.schema.json tests/test_progress.py
before:
src/superclaude/contracts/progress.schema.json:98:              "required": ["packageKey", "planRevision", "sourceRevision", "inputRevision", "stage", "phase", "state", "reason", "tasks", "spec"],
src/superclaude/contracts/progress.schema.json:113:                "phase": {"enum": ["not-started", "running", "blocked", "awaiting-final", "complete", "archived", null]},
tests/test_progress.py:70:                        "phase": "running",
tests/test_progress.py:134:        {"tasks": None, "state": "unknown", "reason": "ledger-truncated", "phase": None}
coupled sites: tests/test_progress.py:134 (the unknown-package test sets phase None); the later producer tasks must give an unknown package a phase value from the six words.
after:
src/superclaude/contracts/progress.schema.json:98:              "required": ["packageKey", "planRevision", "sourceRevision", "inputRevision", "stage", "phase", "state", "reason", "tasks", "spec"],
src/superclaude/contracts/progress.schema.json:113:                "phase": {"enum": ["not-started", "running", "blocked", "awaiting-final", "complete", "archived"]},
tests/test_progress.py:70:                        "phase": "running",
tests/test_progress.py:138:            "phase": "not-started",
tests/test_progress.py:142:    pkg["phase"] = None
