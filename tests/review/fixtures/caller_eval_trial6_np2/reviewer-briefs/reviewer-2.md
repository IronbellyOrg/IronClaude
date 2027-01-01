## T1 card excerpt

(qa lens: coverage, acceptance criteria, verification)
Spec is one sentence with no labelled requirement IDs. Detach: Tasks 1-4. Four files: plan.md:19 and Tasks 1-5. "As specified in remediation-source.md": unverifiable.
F4 (note): plan.md:34 checks leftovers with pgrep -f on the tmp copy path, which cannot see the sleep 60 process. F5 (note): plan.md:70 compares live shim pids before and after without scheduling the "before" read or defining the nothing-listening case.

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix as a finding. Check each acceptance criterion can actually pass or fail as written.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=absent checked_at=2026-12-30 worktree_root=/tmp/caller-eval-_81v1au8 projectPath=/tmp/caller-eval-_81v1au8

Read these from the root /tmp/caller-eval-_81v1au8:
### source.md:1 (whole spec)
### plan.md:1-82
### tests/unit/test_ccsession_tiers.py:574-614, :1051-1065, :1344-1419
### src/superclaude/skills/ccsession-tag/ccsession:752-825
### Makefile:47-52, :165-190

## Coverage slice

| Requirement | Tasks | Status |
|---|---|---|
| INF-001 detach shim from the starting terminal (source.md:1) | T3, T4 | covered |
| INF-002 as specified in remediation-source.md (source.md:1) | none checkable | unverifiable |
| INF-003 code in four files (source.md:1) | T1-T5 | covered |
