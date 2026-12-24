review: 3 of 4

## In plain words

Background: the repair of the one blocking point (a repair step that could overwrite cited evidence) was re-checked.
What each answer does: No answer needed.
Risks: the retry diff rebuild may still replace a refused attempt file with the same diff; no evidence is lost.

## Evidence

Before: the refusal message and the repair rule told the reader to run the original command again onto the same file.
After: "leave this file and report it"; "is never moved with `--from`, copied or written over by another capture (N2)"; "is never repaired (N2)"; "with its no-repair rule (N2)".

N2: resolved. The re-run onto the same file is gone from the refusal message, the repair rule, the commit step and the acceptance check.

Follow-up candidate: R1 (Note) the ban does not exempt the retry diff rebuild on resume.

Coverage: the changed hunks, N2, and the skill and capture code they rely on. No tests were run. QA1 no longer applies, because that repair is gone.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"id": "R1", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "copied or written over by another capture (N2)", "anchor2": "is rebuilt on resume from the recorded tree", "refs": [], "claim": "The ban on writing over a refused file does not exempt the retry diff rebuild on resume, which can replace a refused attempt file with the same diff."}
{"prior": "N2", "status": "resolved"}
```
