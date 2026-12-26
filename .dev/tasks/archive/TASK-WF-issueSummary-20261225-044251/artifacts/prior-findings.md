```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 20
citations_revalidated: 20
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: null
```

## In plain words

Background: this is the review of the plan for issue 1740 (the worktree cleanup script `scripts/worktree_cleanup.py` can delete a file that a committed record under `.dev/tasks/` names by checksum). Two independent reviewers read the plan against its requirements, their cards were debated and merged, and every cited line was read again. The plan covers all five requirements, but it has three blocking faults that must be repaired before anyone builds it.
What each answer does: No answer needed. The workflow repairs the blocking faults on a copy of the plan and reviews the copy again.
Risks: one blocking finding (M4) rests on git behaviour that no one has run; the repair asks for a test that proves or disproves it. If the repairs were skipped, a file named by a record could still be deleted, or the required test run could not pass.

Paths: PLAN is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md`; SPEC is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/source.md`.

## Coverage

All 5 labelled requirements (REQ-1740001 to REQ-1740005) and all 5 inferred requirements map to a task: coverage 1.00 on both counts. Detail: `artifacts/coverage-matrix.md`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "When a committed file under `.dev/tasks/` names the checksum of a file the save would leave out, keep the worktree and report both the file and the record." | SPEC:21 | match |
| INF-002 | "A left-out file that no record names is handled as today." | SPEC:21 | match |
| INF-003 | "A file that cannot be read, or that changes during the check, must not slip past." | SPEC:21 | match |
| INF-004 | "The design must say what reading the left-out files costs and how the check stays fast." | SPEC:21 | match |
| INF-005 | "Both say a file that does not fit is deleted; they need the new exception (then `make sync-dev`)." | SPEC:34 | match |

## Findings

Verdict: FAIL. Three blocking findings, two Medium, three Notes. Merge method: adversarial debate of the two reviewer cards (base: reviewer 1), all five debated points agreed; an independent probe added one escalation (M4) and two items (M7, M8).

### M1. Blocking (Decision): the new change guard breaks an existing test

- **Location:** PLAN:88, PLAN:99-100, PLAN:129; test at `tests/worktree_cleanup/test_save_limit.py:769-815`
- **Requirement:** REQ-1740003 (SPEC:45), REQ-1740005 (SPEC:47)
- **Evidence:** PLAN:88 keeps the worktree when any left-out file's size, modification time or inode changed. The existing test rewrites the left-out file `f2.bin` while terminals close and expects the worktree to be removed. PLAN:100 and PLAN:129 require that test file to pass, and no task changes it.
- **What changes if corrected:** the removal step's behaviour and an acceptance check. Repair agreed in the debate: hash and search a changed left-out file again; keep the worktree only when its new contents are named by a record, it cannot be read, the search fails or it changes again during hashing; otherwise remove as today. The existing test stays unchanged. Add a test where the file is rewritten to named contents while terminals close and the worktree is kept. PLAN lines 28, 88 and 99 change.

### M2. Blocking (Safety): a user's git settings can defeat the search

- **Location:** PLAN:36, PLAN:42, PLAN:57
- **Requirement:** REQ-1740002 (SPEC:44), REQ-1740005
- **Evidence:** PLAN:36 permits exactly one `git grep` command without `--no-line-number`, `--no-column` or `--no-color`, and PLAN:42 refuses any other option. PLAN:57 expects record path, separator, checksum. With `grep.lineNumber=true` git adds a field; the debate judge ran one read-only search with the setting off and on and saw the extra field. The test setup turns global git settings off (`tests/worktree_cleanup/conftest.py:62-63`), so no planned test catches it. The existing diff commands already override user settings (`scripts/worktree_cleanup.py:366-368`).
- **What changes if corrected:** the permitted command gains the three flags, and a test sets the git option locally in the test repository.

### M4. Blocking (Safety): some records are never searched

- **Location:** PLAN:36
- **Requirement:** REQ-1740001, REQ-1740005
- **Evidence:** PLAN:36 passes `-I` (skip files git treats as binary) and matches lower-case hex only, with no ignore-case option.
- **[INFERRED] notes:** [INFERRED] A git attribute can make git treat a plain text record as binary, so the search would skip it and the named file would be deleted without a message. This comes from the probe's knowledge of git and was not run. As a possible data-loss path it stays blocking until verified.
- **What changes if corrected:** `-a` replaces `-I`; the match ignores case or the documentation states the lower-case rule; a test sets an attribute locally in the test repository.

### M3. Medium: two output rules of the save-only command contradict each other

- **Location:** PLAN:107-113
- **Evidence:** PLAN:107 prints a line when the check could not run; PLAN:113 requires output exactly as today whenever no named file is returned, which includes those cases.
- **Default remediation:** narrow line 113 to successful checks with no match and add a warning test.

### M7. Medium: a successful search with unparsed output is not handled

- **Location:** PLAN:57
- **Evidence:** PLAN:57 treats other exit codes, oversized output and a refused command as a failed search and says nothing about exit 0 with a line that does not parse or a checksum that was not asked for.
- **Default remediation:** state that either case keeps the worktree.

### M5. Note: the change guard misses a same-size rewrite that restores the modification time

- **Location:** PLAN:28 (the plan states this limit). Adding the change time to the signature closes most of it.

### M6. Note: "already saved" covers only this run's kept files

- **Location:** PLAN:25, PLAN:82. A file held only by an earlier saved folder can still keep the worktree.

### M8. Note: which records count is narrower than the requirement's wording

- **Location:** PLAN:26, SPEC:43. Only the current commit and the last-fetched development branch are searched and no fetch is made. The user documentation should say so.

Dropped in the debate: reviewer 2's third finding (the review's own coverage table lacks two rows); it does not concern the plan.

Context kept from reviewer 1: files under `.dev/evidence/` are never left out (`scripts/worktree_cleanup.py:4389-4391`); records on a third branch are a scope choice the plan states openly; the read cost is stated (each non-empty left-out file is read once).

## Follow-up candidates

- M3 and M7 (Medium): repaired in the workflow's one Medium pass when no blocking finding is open.
- M5, M6, M8 (Notes): recorded, not repaired by the workflow.
- Probe items not raised to findings (all keep the worktree or are unlikely): the second check must apply the same filters as the first; the new test's edit must run while terminals close; files written inside a nested git folder during terminal close; cache files removed before the left-out set is built; copying a file into `.dev/evidence/` uses save slots. Detail: `adversarial/adversarial/invariant-probe.md`.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 20` = 0.05

## Recommendations

### Recommendation R-001: Repair the change guard as a second check (M1)

- **File:** PLAN
- **Change:** rewrite lines 28, 88 and 99 so a changed left-out file is hashed and searched again and keeps the worktree only when named, unreadable, on a failed search or on a further change; add the rewrite-to-named-contents test.
- **Verifier:** re-review of the changed lines; later `uv run pytest tests/worktree_cleanup/test_save_limit.py -q` passes with the existing test unchanged.
- **Linked finding(s):** M1
- **Priority:** P0

### Recommendation R-002: Pin the search output format (M2)

- **File:** PLAN
- **Change:** add `--no-line-number --no-column --no-color` to the one permitted command in Task 1 and a test with a repository-local `grep.lineNumber` setting.
- **Verifier:** re-review of PLAN line 36 and Task 1's acceptance criteria.
- **Linked finding(s):** M2
- **Priority:** P0

### Recommendation R-003: Search every record as text (M4)

- **File:** PLAN
- **Change:** replace `-I` with `-a`, settle upper-case checksums, and add a test with a repository-local attribute.
- **Verifier:** re-review of PLAN line 36; the attribute test proves or disproves the inferred behaviour.
- **Linked finding(s):** M4
- **Priority:** P0

### Recommendation R-004: Settle the two Medium findings (M3, M7)

- **File:** PLAN
- **Change:** narrow line 113 and add a warning test; state at line 57 that unparsed or unasked output on exit 0 keeps the worktree.
- **Verifier:** the final review after the Medium pass.
- **Linked finding(s):** M3, M7
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 3 keeps the worktree on any left-out file change, but tests/worktree_cleanup/test_save_limit.py:769-815 edits one at terminal close and expects removal. Repair: hash and search it again; keep only if named, unreadable, the search fails or it changes again. Test unchanged; add a rewrite test.","refs":["REQ-1740003","REQ-1740005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":88,"line_end":88},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":99,"line_end":100},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":129,"line_end":129},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/source.md","line_start":45,"line_end":45},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/source.md","line_start":47,"line_end":47}]}
{"id":"M2","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Blocking (Safety): The fixed git grep lacks --no-line-number, --no-column and --no-color. With grep.lineNumber=true the output gains a field, Task 2's parse matches nothing and a named file is deleted. Tests disable global config.","refs":["REQ-1740002","REQ-1740005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":36,"line_end":36},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":57,"line_end":57},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/source.md","line_start":44,"line_end":44}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: Plan line 107 requires a warning when the check could not run during the save-only command, but line 113 requires unchanged output whenever no named file is returned. Narrow line 113 to successful checks with no match and add a warning test.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":107,"line_end":113}]}
{"id":"M4","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Blocking (Safety): -I skips records git treats as binary, even text marked so by a git attribute (unverified by a run); upper-case hex is unmatched. The named file is deleted silently. Repair: -a, a case-insensitive match or documented lower-case rule, and a repository-local attribute test.","refs":["REQ-1740001","REQ-1740005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":36,"line_end":36}]}
{"id":"M5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: The change guard compares size, mtime and inode, so a same-size in-place rewrite that restores mtime passes. Add the change time (st_ctime_ns) to the signature.","refs":["REQ-1740005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":28,"line_end":28}]}
{"id":"M6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: 'Already saved' covers only this run's kept files, so a file held by an earlier saved folder can still keep the worktree.","refs":["REQ-1740003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":25,"line_end":25},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":82,"line_end":82}]}
{"id":"M7","severity":"MAJOR","blocking":false,"category":"data-loss","lens":"reflect-pre","claim":"Medium: A search that exits 0 with a line that does not parse, or a checksum that was not asked for, must keep the worktree instead of counting as no match.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":57,"line_end":57}]}
{"id":"M8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: Only the current commit and the last-fetched development branch are searched and no fetch is made. The user documentation should say which records count.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/TASK-WF-issueSummary-20261225-040331.md","line_start":26,"line_end":26},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-040331/source.md","line_start":43,"line_end":43}]}
```
