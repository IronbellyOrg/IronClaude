review: 3 of 4
verdict: FAIL

## In plain words

Background: this re-checks the revised plan for issue 775 (telling the approver when a later comment or edit cancels an approval) after seven blocking findings.
What each answer does: No answer needed.
Risks: all seven are repaired, but a new sentence in Task 1's check cannot be passed if the owner's yes answers the question already sent. Task 1 would then fail, and the wording work in Task 2, which depends on it, could not start.

## Evidence block (from /tmp/sc-workflow-revise.cqsvnk0l/diff-c2.txt, long lines shortened)

BEFORE (baseline)
```
< slug: TASK-WF-issueSummary-20261225-031620
< Goal: [...] the approver is told once per cancelled approval, in the place the owner agreed [...]
< - An answer has one of two standings. [...] nothing else counts.
< Stop-and-ask point: [...] ask again only by resuming the same message id. Then apply these rules:
< - Q1 with no Owner answer, or an Owner answer without agreement to the GitHub write: Tasks 3 to 5 do not start. [...]
< - When Q1 names the issue comment with standing Owner, the record quotes the owner's own words agreeing to the write.
< - `git status --short` shows no change outside this package after this task.
< [...] or a comment created or edited by anyone other than the watcher's own login, at or after the approval time [...]
< [...] an edit to it or a new comment by a person cancels the approval [...]
< - When Q4 takes the wording: [...] and the steps to approve again.
< Runs only when [...] standing Owner, with the owner's quoted yes to the write.
< [...] add the step `send_due`. For each cancelled approval of the result, in order:
< - when the read or the post answers rate-limited: [...]
< [...] the result holds a cancelled approval. A failure inside the step [...]
< Tests. [...] a set off switch posts none; a failed post writes the failed line [...]
< - [...] two machines running the watcher under one login can both post; no notice is sent at the retry re-check;
< In `docs/designs/issue-watcher.md`: [...] and as a sibling of `cli`.
< - The guide states each of the five limits listed above and the first-runs effect.
```

AFTER (candidate)
```
> slug: TASK-WF-issueSummary-20261225-040206
> Goal: [...] told once per cancelled approval (two runs that overlap can post twice, a limit the guide states: review finding M7) [...]
> - [...] That answer counts only when it answers a message that states the first-batch effect [...] a yes to that message does not count (review finding M5).
> Stop-and-ask point: [...] The one exception is Q1: when no message stating the first-batch effect (see Constraints) has been sent, send one new Q1 message that states it [...]
> - Q1 with no Owner answer, [...] or one given to a message that does not state the first-batch effect (review finding M5): Tasks 3 to 5 do not start. [...]
> - When Q1 names the issue comment with standing Owner, [...] It also holds the id of the message those words answer and quotes that message's sentence stating the first-batch effect (review finding M5).
> - `git status --short` shows no entry outside this package that was not already there when this task started (review finding M1).
> [...] or a new comment, or a later edit to a comment, where the comment was written by an account other than the watcher's own login [...] who wrote the comment decides, not who edited it [...]
> [...] comments written by that account do not, whoever edits them later [...]
> - When Q4 takes the wording: [...] Each guide place and each form also says that [...] whoever makes the edit (`src/superclaude/cli/issue_watch/predicates.py:442-444`) (review finding M2).
> Runs only when [...] with the owner's quoted yes to the write, given to a message that states the first-batch effect (review finding M5).
> [...] add the step `send_due`. It takes a `timeout_for`, [...] when it returns None [...] no further call starts and the step ends with no line [...]
> - otherwise read the `Approved` field events again (`github.approval_events`, [...]) and go on only when the newest set event (by time, then id) still has the cancelled event id [...]
> - when either read or the post answers rate-limited (review finding M6): [...]
> [...] It creates one `cycle.Deadline` (240 s, [...]) before `cycle.run_cycle` and gives the step a `timeout_for` that returns `deadline.timeout_for(cycle.GH_TIMEOUT_S)` [...]
> Tests. [...] a newer `Approved` set event than the cancelled one posts none, a failed approval read posts none [...]
> - An approval given again before the step reads the field events gets no POST (covered by a test) (review finding M6).
> - Every call of the step gets a timeout no longer than the time left, and with no time left none is made (covered by a test) (review finding M4).
> - [...] a run with too little time left [...] sends nothing [...] so can two runs that overlap on one machine [...] a new approval given in the seconds between the last approval read and the post still gets the notice [...]
> - correct the sentence near line 310 that says the watcher never writes to GitHub at all [...]
> [...] Also correct the sentence near line 1002 that only two modules may write to GitHub [...]
> - The guide states each limit listed above and the first-runs effect.
> - The guide no longer says the watcher never writes to GitHub at all, and `docs/designs/issue-watcher.md` no longer says only two modules may write to GitHub (review finding M3).
```

Self-check: a distinctive fragment of all 23 AFTER lines was found in the candidate, and of all 18 BEFORE lines in the baseline.

## Prior blocking findings

"Plan" below means `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040206/TASK-WF-issueSummary-20261225-040206.md`.

| Finding | Status | Why |
|---|---|---|
| M1 (Task 1 check failed on files already there) | resolved | Plan line 50 counts only entries that appeared during the task. |
| M2 (wrong wording of which comments cancel) | resolved | Plan lines 60, 62 and 69 match `src/superclaude/cli/issue_watch/predicates.py:442-444`: the author decides, and creation and last-edit times both count. |
| M3 (two documents still deny the write) | resolved | Plan lines 152, 154 and 163. Both sentences are at `docs/designs/issue-watcher-setup.md:310` and `docs/designs/issue-watcher.md:1002`. |
| M4 (no time limit) | resolved | The two 240 s budgets do not add up. `run_cycle` takes no deadline and starts its own (`src/superclaude/cli/issue_watch/cycle.py:1048`, `:2339-2347`), but the one in `once` starts just before it, so both clocks run side by side and notice calls end by the outer one. `GH_TIMEOUT_S` is real (`src/superclaude/cli/issue_watch/cycle.py:37`). Each read page takes a fresh timeout and returns `budget_exhausted` when there is none (`src/superclaude/cli/issue_watch/github.py:847-850`, `:864`, `:889-899`, `:1168-1173`). |
| M5 (owner not told about the first batch) | resolved | Plan lines 21, 38, 40 and 81 agree on the gate. The new Task 1 check at line 49 has its own fault (N1). |
| M6 (notice on a fresh approval) | resolved | `approval_events` is real (`src/superclaude/cli/issue_watch/github.py:1565-1591`). The approval marker is always the `Approved` field (`src/superclaude/cli/issue_watch/cycle.py:303-309`), and the cycle picks the newest set event by time then id (`src/superclaude/cli/issue_watch/predicates.py:381-394`). Rules for a failed or rate-limited read are stated (plan lines 114, 116). |
| M7 (two overlapping runs post twice) | resolved | Plan lines 15 and 150 state the limit. The reason given is true: `once` takes no all-repository lock (`src/superclaude/cli/issue_watch/cli.py:133-157`) and the store lock ends with the cycle (`src/superclaude/cli/issue_watch/cycle.py:1224-1227`). |

## Findings

### N1. Blocking (Decision): Task 1's new check cannot pass when the owner answers the question already sent (origin=changed)

- **Affected action:** completing Task 1, and so starting Task 2.
- **The check:** plan line 49 says that when Q1 (where the approver is told) names the issue comment with standing Owner, the record must quote the answered message's "sentence stating the first-batch effect".
- **The conflict:** plan line 21 says the message already sent (`msg_41d5cc650075`) does not state it, and expects that a yes to it may arrive ("a yes to that message does not count"). The same line defines standing Owner as the owner's own words, so that yes has standing Owner even though it does not count.
- **Wrong outcome:** plan line 40 handles this case by holding back only Tasks 3 to 5. But if the owner has answered the old message and not the new one, line 49 asks for a sentence that does not exist. Task 1 fails, and Task 2 (plan line 56, "Depends on: Task 1"), which needs no owner answer to Q1, is held up.
- **Smallest repair:** require the quoted sentence only when the answered message states the effect. Otherwise the record says it does not and that Q1 does not count yet.

## Follow-up candidates (Medium, never fail the review)

- **N2 (origin=changed):** plan line 114 looks only at the newest set event. If the approver clears `Approved` after the cycle read and has not set it again (withdrawing, or half way through approving again), the newest set event is still the cancelled one and the notice is posted. The cycle treats a later clearing as no approval (`src/superclaude/cli/issue_watch/predicates.py:396-397`). Possible repair: post only when the newest field event of either kind is that set event.
- **N3 (origin=changed):** no check covers where `once` creates the 240 s deadline. Plan line 135 tests only that the step obeys the `timeout_for` it is given, so a deadline created after `run_cycle` (240 s plus 240 s) would pass every check. Possible repair: a `tests/issue_watch/test_cli.py` case with a fake clock that the cycle advances.

## What I covered

- The changed lines in the supplied diff and the seven prior blocking findings, checked against the source file, the prior report and the revision log.
- Code read: the deadline, cycle start and lock, approval check, skip site and approval marker setting in `cycle.py`; the `once` command in `cli.py`; paged reads, the call budget and approval events in `github.py`; the approval and cancel rules in `predicates.py`; the module import and writer tests; and the two design-document sentences.
- Not done: no commands or tests run, and no diff of my own (the supplied one was used). The earlier Medium and Note findings (M8 to M15) were not rechecked or regraded. Unchanged plan text was read only as context.
- I tried to send this report to the main session as well, and the launch-level guard hook blocked the message. I did not try another route. This final message is the only copy.

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "It also holds the id of the message those words answer and quotes that message's sentence stating the first-batch effect", "anchor2": "so a yes to that message does not count", "refs": ["REQ-775001", "M5"], "claim": "When the owner's yes answers the already sent Q1 message, Task 1's check demands a sentence that message does not contain, so Task 1 fails and Task 2 cannot start."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "go on only when the newest set event (by time, then id) still has the cancelled event id", "refs": ["M6"], "claim": "An approval cleared after the cycle read and not yet set again still gets the cancellation notice."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Every call of the step gets a timeout no longer than the time left, and with no time left none is made", "refs": ["M4"], "claim": "No check would fail if once_command created the 240 s deadline after the cycle instead of before it."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"prior": "M5", "status": "resolved"}
{"prior": "M6", "status": "resolved"}
{"prior": "M7", "status": "resolved"}
```
