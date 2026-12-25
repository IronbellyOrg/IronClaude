review: final, outside the 4-review cap

## Evidence: changed lines

I read both plan files in full. Each BEFORE line is in the earlier plan and each AFTER line is in the current plan, at lines 6, 45, 50, 55, 57 and 71.

BEFORE (baseline)

```text
6:  slug: TASK-WF-plan05FreshnessS-20261225-144558
45: The tests run the six scripts under `src/superclaude/hooks/scripts/` (`freshness-user-prompt.sh`, `freshness-session-start.sh`, `freshness-pre-edit.sh`, `freshness-post-read.sh`, `freshness-subagent-stop.sh`, `auggie-flag-clear.sh`) with `bash`, a temporary `HOME` and made-up hook input on standard input, in the way `tests/hooks/test_freshness_pre_edit_create_case.py:24-35` already does. Every case uses its own fresh temporary home. Where a test must control the order of two processes, it puts small stand-in programs first on a test-only program search path; a stand-in waits on a named pipe and then runs the real program with the same arguments. No test proves an order with a sleep.
50: - Warning text, two cases. In both, `litellm` is registered, the project is not listed, a pending file for the session exists (that is what makes the warning appear), and the environment holds neither `AUGGIE_FIRST_DISABLE` nor `AUGGIE_FIRST_THRESHOLD`. Long-path case: the home and project paths together are longer than 60 characters; the warning holds both `mcp__litellm__augment_code-augment_code_search` and `mcp__auggie__codebase-retrieval` and the words "dismiss state". Short-path case: a temporary home made directly under `/tmp` with a short name and a made-up project path of a few characters, so that home plus project are 30 characters or fewer; the warning holds both names and the words "re-arm warning".
55: - Unsafe ids, counters and reminders. For the ids `a/b` and `a b`, after a run of each of the six scripts no file or folder whose name comes from the id exists under the state folder, and the counters the script keeps are in the files named `unknown.txt`. With an unsafe id neither reminder block writes a pending file or prints a reminder line, also when a server is registered and the project is listed.
57: - Lock, timeout. While the test holds `reads.jsonl.lock`, the trim does not rewrite `reads.jsonl` (same bytes) and leaves no file matching `reads.jsonl.*` other than `reads.jsonl.lock`; the test waits for the trim's end as above, with its own limit above 5 seconds. While the test holds the lock for longer than half a second, the writer still appends its line; the test records how long the writer's whole run took.
71: - `./artifacts/t1-red.md` names a cause for every failing test, and every test of the "must pass before and after" group passes in the log. Each test of new behaviour is seen to fail before the fix, except these, which may pass today: the read-then-edit case for `a/b`, the counter case for `a/b`, the half-second writer case, the no-`flock` case, the flag-clearing script's part of the counter and reminder case, that case's reminder part of the prompt script, and its reminder part of the start script for `a/b` and the empty id. The stop rule applies per case named in the line above, not per test function (each id of the read-then-edit refusal and each script of the marker case is a case of its own): a named case that passes today is a reason to stop and ask (review 2, M1).
```

AFTER (candidate)

```text
6:  slug: TASK-WF-plan05FreshnessS-20261225-145708
45: The tests run the six scripts under `src/superclaude/hooks/scripts/` (`freshness-user-prompt.sh`, `freshness-session-start.sh`, `freshness-pre-edit.sh`, `freshness-post-read.sh`, `freshness-subagent-stop.sh`, `auggie-flag-clear.sh`) with `bash`, a temporary `HOME` and made-up hook input on standard input, in the way `tests/hooks/test_freshness_pre_edit_create_case.py:24-35` already does. Every case uses its own fresh temporary home and runs with `AUGGIE_FIRST_DISABLE` and `AUGGIE_FIRST_THRESHOLD` removed from the environment (review 2, M5). Where a test must control the order of two processes, it puts small stand-in programs first on a test-only program search path; a stand-in waits on a named pipe and then runs the real program with the same arguments. No test proves an order with a sleep.
50: - Warning text, two cases. In both, `litellm` is registered, the project is not listed and a pending file for the session exists (that is what makes the warning appear). Long-path case: the home and project paths together are longer than 60 characters; the warning holds both `mcp__litellm__augment_code-augment_code_search` and `mcp__auggie__codebase-retrieval` and the words "dismiss state". Short-path case: a temporary home made directly under `/tmp` with a short name and a made-up project path of a few characters, so that home plus project are 30 characters or fewer; the warning holds both names and the words "re-arm warning".
55: - Unsafe ids, counters and reminders. For the ids `a/b` and `a b`, after a run of each of the six scripts no file or folder whose name comes from the id exists under the state folder, and the counters the script keeps are in the files named `unknown.txt`. With an unsafe id neither reminder block writes a pending file or prints a reminder line, also when a server is registered and the project is listed. The prompt script's reminder case first places a pending file named from the id (`a b.txt`), with `auggie` registered and the project listed: today the line `auggie_first_required=1` appears, after the repair it does not, and the check for files named from the id counts only files the script creates (review 2, M3).
57: - Lock, timeout. Data for the trim part (review 2, M2): more than 5000 lines in `reads.jsonl`, with at least one recent record the trim keeps and at least one line the trim drops (an expired record, or a cut-off record that is not valid JSON; not a bare number or string). While the test holds `reads.jsonl.lock`, the trim does not rewrite `reads.jsonl` (same bytes) and leaves no file matching `reads.jsonl.*` other than `reads.jsonl.lock`; the test waits for the trim's end as above, with its own limit of 15 seconds, 10 above the trim's 5-second wait; in the first run this case fails on changed bytes, not on that limit (review 2, M2). While the test holds the lock for longer than half a second, the writer still appends its line; the test records how long the writer's whole run took.
71: - `./artifacts/t1-red.md` names a cause for every failing test, and every test of the "must pass before and after" group passes in the log. Each test of new behaviour is seen to fail before the fix, except these, which may pass today: the read-then-edit case for `a/b`, the counter case for `a/b`, the half-second writer case, the no-`flock` case, the flag-clearing script's part of the counter and reminder case, that case's reminder part of the prompt script for `a/b` (review 2, M3), and its reminder part of the start script for `a/b` and the empty id. The stop rule applies per case named in the line above, not per test function (each id of the read-then-edit refusal and each script of the marker case is a case of its own): a named case that passes today is a reason to stop and ask (review 2, M1).
```

## The three checks

Script paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/`. All of this comes from reading the scripts.

**1. The new per-turn reminder test for the id `a b` holds.**
- Today the id `a b` passes the only id test (`freshness-user-prompt.sh:134-135`).
- The pre-placed `a b.txt` sets the trigger (lines 143 to 148).
- `auggie` is accepted (line 156) and a listed project counts as indexed (lines 164 to 168).
- So `auggie_first_required=1` is set and printed (lines 175 and 212).
- Task 3 skips lines 134 to 192 for an unsafe id, so the line stops appearing.
- The must-fail list (plan line 70) does not name reminder parts. The exception list (plan line 71) now excuses only `a/b` for this script. No case is both must-fail and may-pass, and the stop rule does not fire without cause.

**2. The timeout test data holds.**
- Today the trim runs above 5000 lines (`freshness-session-start.sh:36`).
- It waits 5 seconds for the lock and then carries on anyway (line 42).
- It drops expired or invalid lines and replaces the file (lines 44 to 47). One kept record keeps the output non-empty, so the replacement happens and the bytes change.
- The 5-second wait plus filtering fits well inside 15 seconds.
- After Task 4 the trim never rewrites without the lock, so the same data passes.
- Excluding a bare number or string is right: reading a time field from one raises an error that the `?` in the filter does not catch.

**3. Removing the two switch-off variables breaks no listed case.**
- No case needs the elapsed-time threshold. The server, warning and new reminder cases all trigger through a pending file.
- The start script's pending file depends on `source: resume`, not on either variable.
- The flag-clearing script needs the disable switch absent, or it exits at `auggie-flag-clear.sh:8`.

## Findings

**F1. Note. origin=changed** (plan line 71).
- **Issue:** the exception for the per-turn script's reminder part was narrowed from all ids to `a/b`. The start script's exception still names the empty id.
- **Evidence:** the per-turn script already skips the empty id today (`freshness-user-prompt.sh:135`).
- **Consequence:** plan line 55 runs this case for `a/b` and `a b` only, so a builder following it sees nothing wrong. A builder who also adds the empty id would see it pass in the first run with no exception covering it. The stop rule does not fire.

**F2. Note. origin=unchanged** (plan line 55, the sentence the new text follows).
- **Issue:** "also when a server is registered" names no server for the start script's reminder part. The new sentence names `auggie` for the per-turn script only.
- **Evidence:** today the start script accepts only `auggie` (`freshness-session-start.sh:135`).
- **Consequence:** a builder who registers only `litellm` sees the `a b` reminder part pass in the first run, and must switch to `auggie` or ask. Product behaviour is unaffected.

No blocking and no Medium finding.

## Follow-up candidates

- **Remaining earlier Medium finding, not regraded:** "the counters the script keeps" (plan line 55) is still not defined per script.
- **F1 (note):** say which ids the reminder parts run with.
- **F2 (note):** name `auggie` for the start script's reminder part.

## What I covered, and what I did not check

- **Covered:** the six changed lines, and the plan lines they rest on or that rest on them (20, 58, 70, 84, 106 and 115, and Task 4 at lines 126 to 135). I also read the plan's source text, the six hook scripts, the named test helper and the previous re-review.
- **Not checked:** nothing was run, including tests, hooks or `diff`; I relied on the diff output you supplied. I did not open the other existing test files, `hooks.json`, the plugin copies or the plugin differences document. I did not look for new faults in unchanged plan text outside this surface.
- **Delivery:** the launch-level guard hook blocked my one attempt to send this to you by message. I did not retry, so this reply is the only delivery.

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "that case's reminder part of the prompt script for `a/b` (review 2, M3)", "refs": [], "claim": "A builder who also runs the per-turn script's reminder part with the empty id sees it pass in the first run although the narrowed exception no longer covers it."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "also when a server is registered and the project is listed.", "refs": [], "claim": "The start script's reminder part names no server, so a builder who registers only litellm sees it pass in the first run although it is not excepted."}
```
