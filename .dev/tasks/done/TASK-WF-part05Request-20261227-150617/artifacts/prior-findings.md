review: 3 of 4

## In plain words

Background: third review of the part 05 plan. N1 is resolved and no blocking finding is open. The Medium findings below (the first six carried from the second review, listed here for the one repair pass) are to be repaired.
What each answer does: No answer needed.
Risks: none blocking.

## Findings

M1. Medium: a plain history search can miss a marker deleted on a merged side branch (plan decision P6). Fix: `git log --all --full-history`, refuse a shallow clone, and add a test of the merged side branch.

M2. Medium: "unchanged except one" in the Task 1 line about verify for study A misses the sharpest case. Fix: say it also holds when every file is unchanged.

M3. Medium: "frozen folder" is not defined and no test links a folder under `ftd/` (P6, Task 1). Fix: name `cases/scored/`, `prompts/` and `ftd/`, and test a link under `ftd/`.

M4. Medium: a missing file of the fixed list is not stated to refuse the freeze (P2). Fix: refuse, and add it to the Task 1 check.

M5. Medium: `decide/eval/calls.py`, imported by the supervisor and evidence modules, is not on the fixed list (P2). Fix: add it.

M6. Medium: a failed marker write has already replaced `plan/freeze.json` (P7, Task 4 "writes no file"). Fix: restore the previous freeze file on that failure.

M7. Medium: the scorer command reads the study and root hash from the file given as `--freeze` (`ftd/score.py:47-48`), so a damaged or replaced `plan/freeze.json` makes it exit 2 and write no result although the check record is valid. Fix: say that the scored run (part 12) passes the committed copy of its own freeze file, as a known limit in the Task 4 documentation.

## Findings block

```findings-v1
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "or in any commit of the git history", "refs": ["P6"], "claim": "a marker deleted on a merged side branch can be missed"}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "also when the files are unchanged except one", "refs": ["Task 1"], "claim": "the case of an unchanged file set is not tested"}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "any link among the entries of a frozen folder", "refs": ["P6"], "claim": "a linked code folder may not be refused"}
{"id": "M4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "An import of a module that resolves to no file is refused.", "refs": ["P2"], "claim": "a missing fixed-list file may be skipped"}
{"id": "M5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`runner_supervisor.py`, `runner_env.py`, `evidence.py` and `proxy.py`", "refs": ["P2"], "claim": "calls.py is not fingerprinted"}
{"id": "M6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the freeze command writes `plan/freeze.json` first", "refs": ["P7"], "claim": "a failed freeze can leave the freeze file replaced"}
{"id": "M7", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Python and third-party packages, imports of imports", "refs": ["Task 4"], "claim": "the scorer can exit 2 before writing FAIL when the freeze file is damaged"}
```
