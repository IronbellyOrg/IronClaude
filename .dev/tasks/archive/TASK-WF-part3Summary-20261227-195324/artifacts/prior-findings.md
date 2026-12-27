review: 1 of 4

# Plan review: part 3 of issue 1777

## In plain words

Background: an independent check of the plan for the thirteen robustness findings, before any code is written.
What each answer does: No answer needed.
Risks: without the repair, existing tests would fail and the build could not pass its own checks.

verdict: FAIL

### F1: Blocking (Decision)
Writing the path `src/superclaude/agents` plainly in `estimate_lookup.py` fails existing tests (`tests/skills/test_issue_estimate_apply.py:1914-1915`, `tests/skills/test_issue_estimate_lookup.py:958-959`, `tests/skills/test_issue_protocol.py:1315-1326`).
Repair direction: keep the path written as separate parts and leave the existing split; the comment above it says these tests forbid the joined path, so that part of the audit statement is recorded as not to be changed.

### F2: Blocking (Decision)
`tempfile`, `os` and `origin_repo` are outside the script's allowed imports (`tests/skills/test_issue_estimate_apply.py:1918-1933`, `tests/skills/test_issue_estimate_lookup.py:962-975`).
Repair direction: add only `tempfile` to both allowed lists. Use no `os`: the open call built into Python takes the file number from `mkstemp`, `Path.replace` and `Path.chmod` do the rest, and a new file gets mode 0644. Use no `origin_repo`: read the `origin` address from the checkout's repository settings file with `pathlib` and `re` (a worktree's `.git` file names its folder, and `commondir` there names the shared one).

### F3: Medium
Editing `eval_allowed_files.py` changes a hash that the finished eval of issue 1616 froze, so `verify` and `select` on that folder refuse. The pull request text should say so.

### F4: Medium
A failed read of the organization's field list (`issue_prepare.py:843-845`) still lets the priority check print `field unset`.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "write the path `src/superclaude/agents` plainly with a comment that names why it is there (C-0803)", "claim": "The literal path fails existing tests that forbid it."}
{"id": "F2", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "write through one helper that uses `tempfile.mkstemp` in the target folder and `os.replace`", "claim": "The required imports fail two existing allowed-import tests."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "builds the report content the same way `cmd_report` (line 596) does", "claim": "Editing the frozen script makes the finished issue 1616 eval folder refuse, and the plan does not say so."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "When `read_field_values` returns None, the field items are reported as `lookup failed`", "claim": "A failed read of the organization field list still prints field unset."}
```
