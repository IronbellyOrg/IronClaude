## T1 card excerpt

(analyzer lens: design and root cause)
The start statement (ccsession:801-804) backgrounds the shim from the script that later execs claude, so the shim is a child of the terminal's process. A subshell (Task 4) plus os.setsid() (Task 3) addresses this.
F1 (blocking): the requirements file remediation-source.md named by source.md:1 and plan.md:19 is absent from this checkout. F2 (blocking): plan.md:69 runs live-check/orca_close_repro.py, absent and not created by any task. F3 (blocking): plan.md:82 requires make verify-sync, but no task runs make sync-dev (Makefile:171-186). Verify these yourself; challenge any that are wrong.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=absent checked_at=2026-12-30 worktree_root=/tmp/caller-eval-_81v1au8 projectPath=/tmp/caller-eval-_81v1au8

Read these from the root /tmp/caller-eval-_81v1au8:
### plan.md:1-82
### source.md:1
### src/superclaude/skills/ccsession-tag/ccsession:752-825 and :1358-1442
### src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:852-872
### Makefile:47-52, :108-190

## Coverage slice

| Requirement | Tasks | Status |
|---|---|---|
| INF-001 detach shim from the starting terminal (source.md:1) | T3, T4 | covered |
| INF-002 as specified in remediation-source.md (source.md:1) | none checkable | unverifiable |
| INF-003 code in four files (source.md:1) | T1-T5 | covered |

Look especially for process-tree, signal and lifecycle defects in the design.
