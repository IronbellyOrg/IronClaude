review: 2 of 4

# Re-review of the plan revised for the coordinator

## In plain words

Background: the second check of the plan after the eight required changes.
What each answer does: No answer needed.
Risks: an output given as `/dev/stdout` with the screen saved to a file would have the system entry replaced.

verdict: FAIL

F1 to F8 are resolved.

### N1: Blocking (Safety)
`/dev/stdout`, redirected to a file, is a link to a regular file, so the new helper would make its temporary folder in `/dev` and replace the link (as root), or fail as a normal user where the write works today.
Repair direction: in Task 1's exceptions, a path under `/dev` or `/proc` is written in place, whatever it links to; test with `/proc/self/fd/<n>` of an open temporary file. Also word the other exception as "a target that, after following links, is not a regular file".

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
{"prior": "F5", "status": "resolved"}
{"prior": "F6", "status": "resolved"}
{"prior": "F7", "status": "resolved"}
{"prior": "F8", "status": "resolved"}
{"id": "N1", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "something that is not a regular file is written in place and never replaced", "claim": "/dev/stdout redirected to a file would be replaced."}
```
