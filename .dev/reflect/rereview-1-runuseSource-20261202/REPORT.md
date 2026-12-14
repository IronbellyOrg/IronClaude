review: 2 of 3

Reviewer: reflect-reviewer agent (sonnet class, fresh context, read-only). Candidate: .dev/tasks/to-do/TASK-WF-runuseSource-20261202-002217/TASK-WF-runuseSource-20261202-002217.md (sha256 dfa5dd35...5327d). Baseline: .dev/tasks/archive/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md. Transcribed verbatim from the reviewer's message by the coordinator; the message was cut off inside the findings block, see the note at the end.

## Evidence
The changed lines are exactly the `diff -w` hunks in the brief (diff-w.txt). The reviewer read the candidate at lines 40, 60 and 82, and source.md lines 1-80.
- BEFORE, line 40: each live Run id appears "in a sentence that says they must not appear".
- AFTER, line 40: each live Run id appears "each on its own line that also contains the words `must not appear` (M-B1)".
- AFTER, line 60 (Task 3) adds three checker conditions: both guard commands inside `## Guard`; each live Run id on a line with `must not appear`, one line per id; and both guard commands in document order before the first line containing `run-create` or `run-use`.
- AFTER, line 82 (Task 5) adds three mutations: remove one guard command, put a live Run id on a line without `must not appear`, and move a `run-create` line above the guard commands.

## M-B1 conditions
- (a) Both guard commands inside `## Guard`: resolved (line 60). Task 1 line 34 also puts both commands in `## Guard`.
- (b) One line per live Run id with the must-not-appear wording: resolved (lines 40 and 60).
- (c) Guard commands in order before the first `run-create` or `run-use` line: the check is stated, but the plan's own text contradicts it. See F1. Left open, because it is not satisfiable as written.
- (d) One Task 5 mutation per condition: resolved (line 82). The three mutations map to (a), (b) and (c).

## New findings
| id | location | grade | claim |
|---|---|---|---|
| F1 | candidate lines 31, 34 vs 60 | Blocking (Decision) | Task 1 and Task 3's new ordering check contradict each other. Task 3 requires both guard commands before the first line containing `run-create` or `run-use`. Task 1 puts `## Purpose` before `## Guard` (lines 31 and 34). It tells the implementer to write the question "does `run-use` lose queued messages" and to cite `orca orchestration run-create --help` in Purpose. An implementer who follows that text writes `run-create` and `run-use` in Purpose, which precedes the Guard section, so Task 3's checker fails on the real file. The Task 3 acceptance ("passes with the real procedure from Task 1", line 64) and the Task 5 mutation "move a run-create line above the guard commands" then cannot be met by text that follows Task 1. Hard rules and Isolation design, also before Guard, may add more such mentions. |

## Checked
- The reviewer read all of the candidate and the spec. Whether the checker's "each live Run id on a line that also contains `must not appear`" applies to every occurrence or to at least one is unstated. If it is every occurrence, Hard rules (line 32) and the "Run `run_194a4f5c4a71`" text from spec line 71 could trip it. That needs a guess about the implementer's reading, so it is a Medium, not Blocking, and it is not in the findings block.
- Task 5's new mutations match conditions Task 3 states. Task 1's acceptance and Task 3's checker agree on the one-line-per-id rule.
- Tasks 2, 4 and 6 are unchanged and do not touch the new text. The dependency order is unchanged.
- The Purpose-before-Guard conflict was not caused by the revision as such. It arises because the revision added condition (c) on top of the existing Task 1 heading order. Counted as a new finding in changed text.

## Verdict
FAIL (1 Blocking new: F1)

## Findings block
Coordinator's note: the reviewer's first message was cut off here; the complete block was resent by the reviewer and is reproduced verbatim below.

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"both guard commands in document order before the first line containing `run-create` or `run-use`","refs":["plan:31","plan:34","plan:60"],"claim":"Task 1 puts Purpose, which cites run-create and run-use, before Guard, so Task 3's guard-before-first-run-create-or-run-use check fails on a procedure written as Task 1 describes."}
{"prior":"M-B1","status":"open"}
```

Counts of this card (findings-v1 block): blocking 1, label_high 0 (severity MAJOR, not CRITICAL), medium 0 in the block, note 0. The reviewer's text also names one Medium (the "every occurrence" reading of the live-id rule) that is not in the block.
