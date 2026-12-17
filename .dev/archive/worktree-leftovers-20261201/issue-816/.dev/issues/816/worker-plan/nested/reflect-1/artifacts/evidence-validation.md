# Evidence validation of REPORT.md (reflect UC-1, issue 816 plan)

Validator: `evidence-validator` agent (read-only: Read, Grep, Glob). It could not write this file, so the orchestrator saved its table verbatim. Plan = `TASK-WF-designReport-20261201-114648.md`, spec = `source.md`, both in `.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/`.

| citation | claim | verdict | reason |
|---|---|---|---|
| plan:21 | The plan cites the requirements file (N-3). | VERIFIED | Line 21 names Appendix A of that file. Not cited by number in the final report. |
| plan:26 | No claim in the draft. | DROPPED | The draft never cites :26; it backs no claim. |
| plan:36 | Task 1 uses one 10 MiB file (B-3). | VERIFIED | Line 36 is the 10 MiB single-file bullet. |
| plan:38 | Bullet tests only when `.1` opens (B-3). | VERIFIED | No small-current plus large-`.1` case in lines 36-43. |
| plan:51 | `last_bad_reason` key of `audit.REASONS`, else `unknown_reason` (B-2). | VERIFIED | Matches. |
| plan:54 | Tests cover only an unknown exit-0 reason (B-2). | VERIFIED | No bad-line unknown-reason case. |
| plan:56 | E6, E7, E15, E21, E23 covered by Tasks 1 and 4 (M-1). | VERIFIED | Quote matches. Only E15 (rotation) lacks a bullet; E6, E7, E21, E23 are covered. |
| plan:58 | `last_bad_reason` never carries text outside `audit.REASONS` (B-2). | VERIFIED | Contradicts line 51. |
| plan:97 | No production code reads the cron log; Task 7 snippet does (B-1). | VERIFIED | Last sentence of line 97. |
| plan:101 | Reducer tested only with `complete=False` (B-1). | VERIFIED | Only mention of `complete`. |
| plan:112 | Task 6 adds the `cycle_streak` row only to the design doc (M-3). | VERIFIED | Edits `docs/designs/issue-watcher.md` only. |
| plan:117 | The 10.3 sentence says the helper reads through `AuditLog.read_tail` (M-4). | DROPPED | Line 117 only requires a "shared-reader sentence"; the wording is at :112. |
| plan:124 | Task 7 never mentions `complete`, never edits runbook line 332 or the field table. | VERIFIED | Confirmed. |
| plan:127-131 | Acceptance bullets never mention `complete` (B-1). | VERIFIED | Absent from all five bullets. |
| source:125 | Spec wording for an `OSError` on the current file (N-4). | VERIFIED | "ends the call with no lines". |
| source:132 | `.2` to `.4` never opened (M-4). | VERIFIED | Matches. |
| source:133 | Rule for `exhausted` (M-1). | VERIFIED | Defines `exhausted`. |
| source:135 | Bytes bounded across both files (B-3). | VERIFIED | Matches. |
| source:148 | Rotation between opens (M-1). | VERIFIED | Matches. |
| source:203 | Same `unknown_reason` token rule (B-2). | VERIFIED | Matches. |
| source:221 | Caller derives `complete` per source (B-1). | VERIFIED | Matches. |
| source:298 | Spec doc list supports a runbook line-332 edit (M-2). | DROPPED | Line 298 lists other runbook edits, not line 332. |
| source:349 | "Budget counted across both handles" is a required test (B-3). | VERIFIED | Phrase in the Reader row. |
| audit.py:112 | `REASONS = frozenset(REASON_TABLE)`, no token (B-2). | VERIFIED | Grep finds no `unknown_reason` under `src/superclaude/cli/issue_watch/`. |
| cycle.py:1578 | Docstring already false about `launch-prompts.json` (N-7). | VERIFIED | Lines 1572-1574 name it. |
| issue-watcher.md:367 | Stale rationale, true for the health rule (N-1). | VERIFIED | Matches. |
| issue-watcher.md:752 | Helper reduces `.4` to the current file (M-4). | VERIFIED | Matches. |
| setup.md:332 | Exit-1 item keeps the age-only diagnosis (M-2). | VERIFIED | Matches. |
| setup.md:434 | Field table intro, no `cycle_streak` row (M-3). | VERIFIED | Table at line 436. |
| setup.md:558 | Deleting a clause could leave half a sentence (N-8). | VERIFIED | One sentence. |

citations_total: 30
verified: 27
dropped: 3

Orchestrator action: the report was edited so that the two real drops (plan:117 for M-4, source:298 for M-2) no longer rest on those lines; plan:26 was never a citation of the final report. Per the rule, any drop forces `status: partial`.
