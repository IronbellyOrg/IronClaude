argv: git grep -n -F prompt_policy -- . ':!.dev' ':!.claude-audit'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=2 of=2 truncated=no
raw: .dev/evidence/TASK-WF-part10Source-20261226-212827/t2-refs-before-module-20261226T220250Z-91e1bac2.log sha256=91e1bac227205e60f724dbabdd8ce4728322302334e0371d3b2d27cbbca37dcb bytes=218 lines=2 redactions=0
@@ raw 1-2 sha256=91e1bac227205e60f724dbabdd8ce4728322302334e0371d3b2d27cbbca37dcb
PROJECT_INDEX.json:93:      "other_files": ["main.py", "ic.py", "doctor.py", "init_lite.py", "prompt_policy.py", "vocabulary.py"],
tests/cli/test_bash_inspection_policy.py:8:from superclaude.cli.prompt_policy import (
