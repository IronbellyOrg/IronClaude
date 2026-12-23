# Reflect (pre-execution): TASK-WF-inboxListing-20261223-150208

## In plain words

Background: this plan makes the watcher read the coordinator's unread mail with a command that works from the scheduled job. The current command does not, so no new-mail wake is ever sent.
What each answer does: No answer needed. The one blocking finding goes to an automatic repair of a copy of the plan.
Risks: as written, one "done when" line cannot be met, so the implement step would stop at its own check of task 1.

## Verdict

**FAIL (one blocking finding).** Coverage of the source requirements: 100 percent. The source has no requirement ids, so every row was inferred (`coverage_degraded: parsed-sparse`, kept in Tier 1 by `--depth quick`).

Inputs: `.dev/tasks/to-do/TASK-WF-inboxListing-20261223-150208/source.md` (spec) and `TASK-WF-inboxListing-20261223-150208.md` in the same folder (plan). Hashes: `artifacts/input-snapshot.yaml`.

## Coverage

| Source requirement | Source lines | Plan lines |
|---|---|---|
| One allowed command, limit written once, everything else refused | 23 | 30, 43, 51 |
| Unread rows only; own wake and ask relay left out | 24 | 35, 52 |
| No second wake, shown by a test | 25 | 41, 53 |
| Dated runbook line, record kept | 26 | 61-72 |
| Six named files | 28-32 | 30-45, 61-63 |
| Out of scope held | 34-38 | 17-22 |
| Tests pass, changed tests fail first, lint passes | 42-43 | 50, 54 |

## Findings

### F1: Blocking (Decision): the "fail against the old source" line cannot be met

Plan line 50 says "the new and changed tests fail against the old source". Some of the tests the plan adds must pass on both:

- The old policy admits only the old read (`src/superclaude/cli/engine/allowlist.py:91-95`), so every new refusal of a listing form (plan line 30: `--run`, `--full`, another limit, no `--terminal`) is already refused by the old code.
- If a test file imports the new row-limit constant, the whole file fails to load on the old code, so those cases would count as failing without testing anything.

Correcting it changes an acceptance check. The same requirement is at `source.md:42` ("fail before the source edit"), in a fixed copy of the request written by the planning session; the coordinator's own quoted words (`source.md:5-7`) do not contain it. A narrowed line: tests of the new behaviour fail on the old source; refusal and failure guards that already pass there are listed by name in `t1-red-green.md`.

### F2: Note: the runbook row keeps its old statements

`docs/developer-guide/sweep-engine-runbook.md:39` keeps "peek only" and "Not fixed by this change" beside the new dated text. The plan (line 63) requires every existing word to stay, and `tests/engine/test_runbook.py:404` requires "Not fixed".

### F3: Note: no rejected case is named for another mailbox

`source.md:23` says "No other mailbox". Plan line 30 lists refused forms but not a listing of a terminal's mailbox. The stated pattern refuses it.

### F4: Note: keep the other half of the assertion at line 344

`tests/engine/test_callsite_static.py:344` also requires exactly one command list in the source file. Plan line 45 should keep that half.

### F5: Note: one comment sentence is no longer exact

With a 200-row limit a message can leave the list unread. `src/superclaude/cli/sweep/inbox_source.py:20-22` says one that leaves was read. Plan line 36 rewrites that docstring. The same sentence stands in `src/superclaude/cli/coord_watch/changes.py:453-455`, a file the plan leaves alone. Behaviour is unaffected.

## Checked, no finding

- The call-site test resolves only a file's own constants (`tests/engine/callsites.py:63-75`), so the two changes at plan line 45 are needed.
- The module's command list splices the new template with no edit (`src/superclaude/cli/sweep/module.py:414`).
- A row that leaves the list is dropped and announces nothing (`src/superclaude/cli/coord_watch/changes.py:452-459`).
- Sender and read flag, from real reads earlier in the planning session (in its transcript, not in the repo): 243 of the newest 500 rows had `from` equal to `coord-watch` or `ask-relay`, so the watcher's own wake is left out and cannot re-wake it; `handled` printed as a JSON true, not a string or number. An unread `false` value was seen only in the coordinator's probe.

## Risks outside the plan

- Every other unread message type, heartbeats included, will be announced, at most once per scan. It may repeat Orca's own notice (design question Q-D3).
- The first successful read is silent for mail already unread.
- No test was run and no live command was run in this review.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "the new and changed tests fail against the old source", "refs": ["source.md:42"], "claim": "Refusal cases that the plan adds also pass on the old source, so the acceptance line cannot be met and task 1 would fail its check."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "keep every word that is there, it is the dated record", "refs": [], "claim": "The runbook row keeps older statements beside the new dated text."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "so are a listing with no `--terminal`, with `--run`", "refs": ["source.md:23"], "claim": "No rejected case is named for a terminal mailbox."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The assertion at line 344 checks the literal through `inbox_argv`", "refs": [], "claim": "The one-literal half of that assertion is not said to stay."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Rewrite the module docstring", "refs": [], "claim": "A comment in an unchanged file says a message that leaves the list was read."}
```
