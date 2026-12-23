review: 2 of 4

# Re-review of the repaired plan TASK-WF-inboxListing-20261223-151155

## In plain words

Background: the second review of the inbox-fix plan, after its one blocking fault was repaired on a new copy.
What each answer does: No answer needed.
Risks: none blocking; the two notes below concern how the "old code" test run is made and an unamended sentence in the request file.

Saved by the orchestrating session from the reply of the read-only `reflect-reviewer` agent.

**verdict: PASS**

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Step 1: evidence block

BEFORE (baseline)
```
< slug: TASK-WF-inboxListing-20261223-150208
< - `uv run pytest tests/sweep tests/engine tests/coord_watch -q` passes; the new and changed tests fail against the old source, and `./artifacts/t1-red-green.md` records both runs.
```

AFTER (candidate)
```
> slug: TASK-WF-inboxListing-20261223-151155
> - `uv run pytest tests/sweep tests/engine tests/coord_watch -q` passes; tests of the new behaviour fail against the old source, and `./artifacts/t1-red-green.md` records both runs and names the refusal and failure guards that already pass there (F1).
```

## Prior blocking finding

F1: resolved. The line now requires failure only from tests of the new behaviour, so it can be met. Those tests can fail on the old code: it runs `check` (`src/superclaude/cli/sweep/inbox_source.py:49`), rejects a reply with no Run id (line 85) and reads the sender from `from_handle` (line 94).

## Notes (follow-up candidates, not blocking)

- F6: `tests/engine/test_callsite_static.py` will use the new row-limit constant (candidate line 45), so it will not load on the old code. One pytest run over the three folders would then run no test; run the files separately, or let the run continue past load errors, to name what already passes.
- F7: `source.md:42` still says all new and changed tests fail on the old code. The plan narrows it on purpose.

## Covered

The two changed lines, F1, and the source and test files they depend on. No command and no test was run. The first review's four other notes concern unchanged lines and were not rechecked.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "records both runs and names the refusal and failure guards that already pass there", "refs": ["source.md:42"], "claim": "A test file that uses the new constant will not load on the old code, so a single three-folder run there runs no test unless the files are run separately."}
{"id": "F7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "tests of the new behaviour fail against the old source", "refs": ["source.md:42"], "claim": "The request file still says all new and changed tests fail on the old code, which the plan correctly narrows but the request file does not."}
```
