review: 2 of 4

(Persisted by the coordinator from the reflect-reviewer report; the long BEFORE/AFTER copies of the six diff hunks are replaced by the pointer to the diff file `/tmp/rereview1.diff`, whose content is the verbatim `diff -w` output of the baseline and candidate named below.)

## Step 1: Evidence block

Candidate: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231944/TASK-WF-remediationSourc-20261220-231944.md (sha256 d958e705a5f731d1dbda0400debe08cb55607a069c07177540681684d16419ce, supplied; the reviewer could not compute it). Baseline: .dev/tasks/archive/TASK-WF-remediationSourc-20261220-222550/TASK-WF-remediationSourc-20261220-222550.md (sha256 18723e182b357ab6cbd0a2f026124db00bf76c3cf0a339350db31ce84715a8ca). Prior report: .dev/reflect/pre-remediationSourc-20261220222731/REPORT.md (sha256 a056c155beb0051f2903c7bebe6deb15b5ad30ba7d94b1df7f8912fb0db9a9ce).

Six changed hunks (candidate lines): 5-6 (`depth: quick`, new slug), 22 (Constraints bullet: the three make commands are run on the finished change, a failure that already exists is recorded, not repaired, never run `make sync-dev`), 44 (`depth = 100_000`, no `import sys`), 47-48 (the acceptance bullet about `sys.getrecursionlimit()` deleted), 61 (Task 3 now says "the deeply nested damaged line of Task 2 (the 100000-deep line)"), 70 (new Task 3 acceptance bullet: with Tasks 1 to 3 applied, the make commands are run and their output saved to `./artifacts/t3-make-checks.log`; `make lint` and `make test` report no failure in the two files and every `make verify-sync` failure line is a `MISSING in .claude/` line).

Self-check: the grep of the quoted lines was not run (the reviewer has no shell); the lines were compared by eye with the candidate (lines 5, 6, 22, 44, 61, 70) and the baseline (lines 5, 6, 22, 44, 48, 62).

## Analysis

Prior blockers:
- F1 resolved: line 44 now sets `depth = 100_000` (source.md:21) and no longer asks for `import sys`; the bullet with the false reason is deleted; Task 3 names "the 100000-deep line" (line 61). Python 3.12 and 3.14 remain untested (already recorded).
- F2 resolved: line 5 declares `depth: quick`, the plan has 2 phases (lines 24 and 51), inside the quick range 2-4 (phase-templates.md:13). Whether the gate reads its depth from the frontmatter or the run's `--depth` flag could not be settled; a Note, not blocking.
- F3 resolved: line 22 drops "stay green", names the existing `MISSING in .claude/` failure and forbids `make sync-dev` and writes under `.claude/`. The new bullet at line 70 has its own defect, R1 (a new defect in the fix, not F3 coming back).

New findings on the changed lines:
- R1: Blocking (Decision). The new verify-sync acceptance check cannot pass as written. origin=changed, refs F3. The check requires "every `make verify-sync` failure line is a `MISSING in .claude/` line". Each MISSING line sets `drift=1` (Makefile:185-186); once `drift=1` the target prints `❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/.` and exits 1 (Makefile:385-389), and make adds its own error line. Line 22 states MISSING lines already appear in this checkout, so at least two failure lines that are not MISSING lines are certain; read literally, Task 3 fails on exactly the expected result, and the failure line tells the executor to run `make sync-dev`, which line 22 forbids. Fix: allow the closing "Drift detected" line and make's error line; better, require that the run shows no failure line other than ones present before the change, which means recording a before-change run.
- R2: Medium. Task 3 still does not stand alone. origin=changed, refs F4. Line 61 adds "(the 100000-deep line)" but the bytes still have to be looked up in Task 2; the plan does not say the line must contain the exact bytes `"repaired"` or it is skipped before parsing, nor spell out the non-prefix second mirror line or the trailing newline of the readable `repaired` line in the second test. The prior fix for F4 was only partly applied.
- R3: Note. Lines 55 and 70 disagree about dependencies: line 70 says "with Tasks 1 to 3 applied" but Task 3 names only "Depends on: Task 1".

Plan rules checked on the changed lines: no checkbox or numbered lines; every task keeps `Covers:` and `Acceptance criteria:`; `Depends on:` names only a lower task; phase count 2 within quick 2-4; the 100000 depth matches source.md:21; all three make commands of source.md:26 are run (line 70), apart from R1; the two allowed files unchanged (lines 19 and 71).

Verdict: FAIL (one blocking finding is open: R1).

## Follow-up candidates

- R2 (Medium): spell out the damaged-line bytes, the non-prefix second mirror line (for example `{"event_id": "m2"}` plus a newline) and the trailing newline of the readable line in Task 3.
- R3 (Note): make Task 3 depend on Task 2, or reword line 70 as "with Task 1 and Task 3 applied".
- Note: confirm whether the gate reads its depth from the plan's frontmatter or from the run's `--depth` flag.
- Note: the log artifact path `./artifacts/t3-make-checks.log` sits a little awkwardly next to the two-file limit at line 71; it is a task-package artifact, not a code change.

Coverage: the 6 changed hunks in /tmp/rereview1.diff, the prior blockers F1 to F3, and F4 only where line 61 touched it; unchanged text beyond that and the prior Notes N1 to N5 were not reviewed; no hashes computed, nothing run.

## Findings block

```findings-v1
{"id": "R1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "every `make verify-sync` failure line is a `MISSING in .claude/` line", "refs": ["F3"], "claim": "Any run with a MISSING line also prints the Makefile:388 'Drift detected' failure line and make's error line, so the Task 3 check fails on the expected output and points the executor to the forbidden make sync-dev."}
{"id": "R2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the deeply nested damaged line of Task 2 (the 100000-deep line)", "refs": ["F4"], "claim": "Task 3 still leaves the exact damaged-line bytes, the non-prefix mirror line and the readable line's trailing newline to be looked up in Task 2, so its reviewer cannot check them alone."}
{"id": "R3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "with Tasks 1 to 3 applied, `make lint`, `make test` and `make verify-sync` are run", "refs": [], "claim": "The bullet needs Task 2 applied, but Task 3 declares a dependency on Task 1 only."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```
