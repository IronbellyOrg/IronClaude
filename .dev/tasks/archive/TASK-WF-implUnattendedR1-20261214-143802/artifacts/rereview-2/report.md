review: 4 of 4

# Re-review of plan revision 2 for issue 733 (saved by the coordinator from the reviewer's message; the per-hunk evidence block is shortened to a pointer to diff-w.txt in this folder)

Candidate: .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-143802/TASK-WF-implUnattendedR1-20261214-143802.md (sha256 9bfc0eb35cb66b646dd3a24a0eb7dad43ab8f06d0eb91875e839137161da0180)
Baseline: .dev/tasks/archive/TASK-WF-implUnattendedR1-20261214-130614/TASK-WF-implUnattendedR1-20261214-130614.md

Prior Medium findings F1 to F5: all resolved. Owner orders OD-1, OD-2, OD-4 (items 1 to 7) and F6: delivered. OD-3 (waiver): delivered across the plan with the gaps N2 and N7.

## Findings

| # | Grade | Origin | Location | What is wrong |
|---|---|---|---|---|
| N1 | Blocking (Decision) | changed | Task 1 parse paragraph, Task 7 intake | The plan says E-NO-SOURCE for an inline prompt under --unattended comes from SKILL.md Wave 0 step 3. Step 3 does the opposite: SKILL.md line 71 accepts leftover text as an inline prompt and persists .dev/implement/<slug>/source.md. Task 8 keeps step 3 byte-identical and Task 7 does not name that bullet among the clauses refs/unattended.md replaces. After F4 removed the parse test row, no acceptance check proves the refusal (issue acceptance item at source.md:173). An executor following the ref plus SKILL.md writes the substitute source file that Task 4 says is never created; with --waive-plan-review the persisted file is a readable plan, so the gate passes and an unreviewed inline prompt builds. Fix: in Task 7 name the step 3 inline-prompt bullet as replaced under --unattended (leftover text with no path stops with E-NO-SOURCE, nothing persisted, before the gate); correct the pointers in Tasks 1 and 7; add a Task 11 pin; list the move from parse in the Constraints departures. |
| N2 | Medium | changed | Task 4 waiver paragraph | Never-succeeded for a waived run depends only on the optional --plan-review-json; no task wires the gate output into it. The helper could derive the waiver from the --command token. |
| N3 | Medium | changed | Task 4 F3 sentence | write refuses every blocked result without a question file, but Tasks 5 and 7 never tell the executor to write one for E-PLAN-NOT-REVIEWED fail-review results, preflight blocked results or --stop none with a halt. |
| N4 | Medium | changed | Task 3 top-level keys | "All seven WC-4 keys always present" but reason is written only when failed or blocked, so succeeded and partial contracts can lack a key the sweep requires. |
| N5 | Medium | changed | Task 4 MF-1 fixture | classify.py uses a relative import; loading it by path can raise ImportError and a skip makes the contract_problems check vacuous. Import the installed package instead. |
| N6 to N10 | Note | changed | Constraints, Task 6, Task 7, Task 11 | waiver task list omits Tasks 3, 7, 10; waiver has no hint or Options row in Task 6; resume wording against Task 9; managed-workspace line 36 has several staging clauses; the PR-body mention of the follow-up issue is missing. |

verdict: FAIL

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "decision", "anchor": "`E-NO-SOURCE` and `E-SOURCE-MISSING` come from the protocol's own source resolution (Wave 0 step 3), not from `parse`", "claim": "SKILL.md Wave 0 step 3 (line 71) accepts and persists an inline prompt; no task makes refs/unattended.md replace that bullet and no acceptance check proves the inline-prompt refusal, so a waived inline prompt can build."}
{"id": "N2", "severity": "MAJOR", "blocking": false, "category": "drift", "anchor": "When `--plan-review-json` has `waived: true`, `implement.plan_review` is the mapping", "claim": "Never-succeeded for a waived run rests on an optional input that no task wires to the gate output."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "drift", "anchor": "Every other `blocked` result needs a question file, and `write` refuses it (exit 2, nothing written) without one", "claim": "No task tells the executor to supply a question file for fail-review, preflight blocked results or --stop none with a halt."}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "drift", "anchor": "so all seven WC-4 keys are always present; OD-4 item 2) and `reason` (when failed, and when blocked, carrying the STOP code)", "claim": "reason is conditional, so succeeded and partial contracts can lack a WC-4 key the sweep requires."}
{"id": "N5", "severity": "MINOR", "blocking": false, "category": "drift", "anchor": "imported by path in the test, skipped when absent", "claim": "classify.py uses a relative import; a by-path load can raise ImportError and a broad skip makes the check pass with nothing checked."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
{"prior": "F5", "status": "resolved"}
```
