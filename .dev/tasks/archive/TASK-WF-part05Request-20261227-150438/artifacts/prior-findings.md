## In plain words

Background: second review of the part 05 plan (the regenerated one). B1 to B4 are resolved.
What each answer does: No answer needed.
Risks: a failed verify could leave no check record the scorer accepts.

## Findings

N1. Blocking (Decision): a failed verify can leave no usable check record, so the study does not end in FAIL "integrity" (plan P5, line 34; `ftd/formats.py:291-293`; `ftd/robustness.py:33-36`; SPEC.md:184). Fix, in P5: verify always returns the expected study name and root hash, never a recomputed one. Every failure, links included, returns a failed result with a non-empty path, `plan/freeze.json` when the freeze file itself is the problem. Add one acceptance check in Task 1: each kind of failure makes a valid `ftd-check/1` record, and the scorer's verdict function turns it into FAIL "integrity".

M1. Medium: the history search can miss a marker deleted on a merged side branch (plan P6). Fix: `git log --all --full-history`, refuse a shallow clone, test the merged side branch.

M2. Medium: "unchanged except one" misses the sharpest case (Task 1 acceptance line about verify for study A). Fix: say the check also holds when every file is unchanged.

M3. Medium: "frozen folder" is not defined and no test links a folder under `ftd/` (plan P1, P6, Task 1). Fix: name `cases/scored/`, `prompts/` and `ftd/` and test a link under `ftd/`.

M4. Medium: a missing file of the fixed list is not stated to refuse the freeze (plan P2). Fix: refuse, and add it to the Task 1 check.

M5. Medium: `decide/eval/calls.py`, imported by the supervisor and evidence modules, is not on the fixed list (plan P2). Fix: add it.

M6. Medium: a failed marker write has already replaced `plan/freeze.json` (plan P7, Task 4 "writes no file"). Fix: restore the previous freeze file on that failure.

K1. Note: a package folder wins over a module file of the same name. K2. Note: the temporary marker file must not end in `.json`. K3. Note: list the five required files by name.

## Findings block

```yaml
- id: N1
  severity: CRITICAL
  blocking: true
```
