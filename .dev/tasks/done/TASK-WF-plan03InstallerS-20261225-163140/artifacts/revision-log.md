# Revision 1 log

- old package: TASK-WF-plan03InstallerS-20261225-162108
- new package: TASK-WF-plan03InstallerS-20261225-163140
- old plan sha256: 063b2a072ecf31167b35bdefa5060b3793eec7e848c8a6c12f8e4dd1acaf2974
- review report: .dev/reflect/pre-TASK-WF-plan03InstallerS-20261225-162108-20261225162504/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 3}
- route: medium

## Fix map

pass_kind: medium

```fixmap-v1
F1: applied - The cache-folder check now runs the installer from a copy of the skill made without `__pycache__`, so a cache folder left in the source cannot affect the result.
F2: applied - Added a guard test for the second installer run, named it as the proof in Task 3, and replaced the fixed test counts that the addition made wrong.
F5: applied - Added a test for a copy of the skill without `retention.py` and listed it among the tests Task 3 must pass.
```
