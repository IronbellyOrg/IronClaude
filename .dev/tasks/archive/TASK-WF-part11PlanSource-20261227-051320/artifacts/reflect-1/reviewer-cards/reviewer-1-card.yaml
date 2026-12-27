persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6
findings:
  - {id: F1, severity: MAJOR, blocking: true, claim: "Task 2 requires backup_if_differs be called only in install_keep.py, but install_hooks.py:307 also calls it and the plan forbids changing that file, so the check cannot pass.", plan_line: 56, code: "src/superclaude/cli/install_hooks.py:307", verified_by_orchestrator: true}
  - {id: F2, severity: MINOR, blocking: false, claim: "The plan omits the source's pull request wording (Refs #1766 part 11, no closing word); make test before commit has no check either."}
  - {id: F3, severity: MINOR, blocking: false, claim: "Task 2's test run omits tests/cli/test_install_failures.py, which forces copy errors in four of the changed installers."}
  - {id: F4, severity: MINOR, blocking: false, claim: "_copy_tree accepts backups=None; the plan's helper appends to the caller's list without saying how None is handled. Both current callers pass a list."}
