review: 3 of 3
verdict: PASS

# Re-review report (condensed by the orchestrator from the reviewer's inline reply; the reviewer was read-only)

Candidate: `.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185123/TASK-WF-issueSummaryRev-20261216-185123.md` (sha256 2f81a30304c4ac4d9045c31f9f2a6b05a5e6028993a3c2ed35ce1157d3f06f24). Baseline: `.dev/tasks/archive/TASK-WF-issueSummaryRev-20261216-184116/TASK-WF-issueSummaryRev-20261216-184116.md`.

covered: The five changed hunks (plan lines 6, 24, 229, 233, 237 to 238, 242) against the baseline; prior finding F1; the release-prep ledger the repair names (all 46 lines); agreement of Task 13 with the Constraints bullet and the Goal; plan shape (13 tasks, requirement ids only on `Covers:` lines, no numbered or checkbox lines); no test reads that ledger. Not verified by reading: tracked status (the orchestrator confirmed it with `git ls-files --error-unmatch`).

prior: F1 resolved. The AFTER text names the tracked ledger (lines 24 and 237), adds a step that writes one dated line into each of its seven rows keeping every status and count, replaces the false "not on origin/integration, nothing to edit" disposition, has the index cite those rows, and adds an acceptance bullet; the file and the seven rows exist.

## Findings

- N1 | Medium: the ledger step tells the builder to copy each note's "disposition and evidence from the Release-prep reader bullet" into the tracked ledger, but for two notes that bullet holds no real evidence. R-08: the bullet's evidence is "disclosed in that unit's ledger", and that ledger's R-08 row does not mention the leftover gap (`scripts/release_prep.py` `_show` returns None on any failed `git show`, the same as "file absent"). R-10: the bullet says "(no change)" with no reason. The acceptance bullet checks only that the line exists. Evidence: plan lines 233 and 237, ledger line 14, `scripts/release_prep.py:263-265`. Consequence: the dated lines for R-08 and R-10 could be written without evidence, against "evidence-backed" in the thirteenth requirement; not blocking because no decision, destination or acceptance check changes. Fix: take each row's evidence from the finished and re-checked index row; have the R-08 line state the leftover gap itself; give R-10 its reason.
- N2 | Note: "the untracked `.dev/issues/1387` folder is not tracked" says the same thing twice. Fix: "the `.dev/issues/1387` folder is not on `origin/integration`, so no new test reads it".
- N3 | Note: every Links cell of the release-prep ledger still points at `.dev/tasks/to-do/TASK-WF-fixEveryFindingO-20261215-055052/artifacts/...`, while the package now lives under `done/`. Fix (optional): allow the path correction in the ledger step.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "gives that note's disposition and evidence from the Release-prep reader bullet", "refs": [], "claim": "The ledger step copies R-08 and R-10 dispositions whose evidence in the bullet is a self-reference or absent."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the untracked `.dev/issues/1387` folder is not tracked", "refs": [], "claim": "Redundant wording."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Nothing else in the file changes", "refs": [], "claim": "The ledger's Links cells keep the old to-do path."}
{"prior": "F1", "status": "resolved"}
```
