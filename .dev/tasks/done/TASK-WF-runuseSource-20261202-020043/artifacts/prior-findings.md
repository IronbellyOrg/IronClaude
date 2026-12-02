review: 3 of 3

Reviewer: reflect-reviewer agent (sonnet class, fresh context, read-only). Candidate: .dev/tasks/to-do/TASK-WF-runuseSource-20261202-002517/TASK-WF-runuseSource-20261202-002517.md (sha256 f9a0023162341a2b90f2f37a19cdb917c66865e9a68571c8539edb95f5ca61e7). Baseline: .dev/tasks/archive/TASK-WF-runuseSource-20261202-002217/TASK-WF-runuseSource-20261202-002217.md (sha256 dfa5dd35...5327d). Transcribed verbatim from the reviewer's messages by the coordinator (its first message was cut off inside the findings block; the complete block was resent and is reproduced below). The coordinator re-read plan:35, :60, :82 and :85 and confirms F2.

## Evidence
BEFORE (baseline): Task 3 (c) read "both guard commands in document order before the first line containing `run-create` or `run-use`". Task 5 read "move a `run-create` line above the guard commands".
AFTER (candidate): Task 3 (c) at plan:60 reads "before the first line of the `## Steps` section that contains `run-create` or `run-use` (F1: prose mentions in `## Purpose`, `## Hard rules` and `## Isolation design` are not checked by this condition)". Task 5 at plan:82 reads "move the first `run-create` command line of `## Steps` above the `## Guard` section (F1)". The `slug:` line also changed (plan:6). The reviewer confirmed both changed lines match the coordinator's diff.

## Prior blockers
- M-B1 (a), guard commands inside `## Guard` (plan:60): resolved.
- M-B1 (b), each live id on a `must not appear` line, one per id (plan:40, plan:60): resolved.
- M-B1 (c), guard commands before the first run-create or run-use line of `## Steps` (plan:60): resolved. A procedure that follows Task 1 satisfies it, because Guard comes before Steps and Purpose is no longer scanned.
- M-B1 (d), negative tests (plan:82): resolved for the remove-guard-command and live-id-without-`must not appear` mutations. The third M-B1 mutation is a new blocker, F2 below.
- F1, unsatisfiable (c) because of Purpose prose: resolved at plan:60.

## New findings
| id | location | grade | claim |
|---|---|---|---|
| F2 | plan:82 against plan:60 | Blocking (Decision), unpassable-check | The Task 5 mutation cannot make any checker fail, so its acceptance criterion cannot pass. |

F2 detail:
- Plan:60 limits condition (c) to lines inside `## Steps` and says prose elsewhere "is not checked".
- Plan:82 moves the first `run-create` line of `## Steps` to above `## Guard`, which is outside Steps.
- After that move, `## Steps` still has its other `run-create` or `run-use` lines. Plan:35 lists create Run A and Run B, then `run-use` to B, then `run-use` back to A. The first remaining such line is still after the guard commands, so (c) passes.
- The `env -i` rule (plan:60) and the seven-heading rule (plan:60) are also untouched, because the moved line keeps its `env -i` prefix.
- No other condition fails either, so `_check_procedure` does not raise.
- An implementer who follows plan:60 and plan:82 as written builds a case that expects `AssertionError` while the checker passes. That fails plan:85, "every case raising `AssertionError`".
- A fix is either to move the line to before the guard commands inside `## Steps`, or to make (c) cover the whole document except the three named prose sections.
- The mutation could instead place the line in Purpose, Hard rules or Isolation design, but that is also unchecked by plan:60.

## Checked
The reviewer walked Task 3 against a procedure that follows Task 1 in its heading order.
- Seven headings, Task 1 literal strings, O1 to O5: satisfiable (plan:36, plan:40, plan:41).
- `env -i` rule: satisfiable, but Purpose's `orca orchestration run-create --help` (plan:31) must carry `env -i` or be reworded. The implementer controls this.
- Reset-only-with-`never` rule: satisfiable (plan:32).
- (a) and (c): satisfiable.
- (b): satisfiable under the existence reading, which review 2 settled and was not re-graded.
The reviewer also checked the other Task 5 mutations: removing each heading, removing `env -i`, adding a reset line without `never`, removing a live id, the three result-file cases, and deleting the contract clause. Each is applicable and fails a stated condition. Only the moved-`run-create` mutation fails to trigger anything.

## Verdict
FAIL (1 Blocking open: F2).

## Findings block
```findings-v1
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"move the first `run-create` command line of `## Steps` above the `## Guard` section (F1)","refs":["plan:82","plan:60","plan:85"],"claim":"The moved line leaves ## Steps, which condition (c) does not scan, and later run-create or run-use lines in Steps still follow the guard, so no checker raises and the case cannot pass."}
{"prior":"M-B1","status":"resolved"}
{"prior":"F1","status":"resolved"}
```

Counts of this card: blocking 1, label_high 0 (severity MAJOR, not CRITICAL), medium 0, note 0.
