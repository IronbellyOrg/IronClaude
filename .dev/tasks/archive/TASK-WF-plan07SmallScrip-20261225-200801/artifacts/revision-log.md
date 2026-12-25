# Revision 1 log

- old package: TASK-WF-plan07SmallScrip-20261225-195313
- new package: TASK-WF-plan07SmallScrip-20261225-200801
- old plan sha256: d1e2128dbd281b275e3be79c99a81e455fa27081115ba17b11282a65be96a68e
- review report: .dev/reflect/pre-plan07SmallScrip-20261225195911/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 3, "note": 0}

## Fix map

# Fix map of the blocking pass (reviser output, 2026-12-25)

Byte size before 14,689, after 15,535. M1: 798 added, 55 deleted. M2: 168 added, 65 deleted (the reviser's hand counts).

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "The second constraint (line 20) now names the newly checked commands and their two stricter results, lines 28 and 33 are corrected to match, Task 1 gains a changed-verdict test (line 46) listed among the expected failures (line 58), and Task 4's condition (line 104) says those commands go on to the Python check."}
{"id": "M2", "action": "applied", "reason": "Task 1's reminder test (line 44) now runs with only a temporary HOME and the program search path, and the matching acceptance check (line 61) is narrowed to new tests."}
```
