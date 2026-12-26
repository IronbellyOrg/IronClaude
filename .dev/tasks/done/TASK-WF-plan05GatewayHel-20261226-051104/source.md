# Local gateway helper and model data: bad input gets an answer instead of a failure

Sub-issue 5 of 5 of issue 1779 (audit follow-up: 18 findings in the crash-recovery skill and the session launcher skill). Closes findings C-0778, C-0779, C-0780, C-0781, C-0782, C-0783 and C-0784 (all low).

## In plain words

Background: every session talks to its model through a small local helper program of the session launcher skill (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`), which reads its model list through `models.py` in the same folder. Seven small faults make it fail or misbehave on bad input: a rule that parks a model after a "not found" answer applies to every kind of request instead of only message requests; a malformed length header, an unreachable gateway on the model list request, a wrong type in the model data and a bad number on the command line each end in an error dump or a dropped connection; a log line is written while a lock is held; and the "port already in use" message only appears on macOS.
What each answer does: No answer needed. This is a work item; its plan is approved separately.
Risks: merging does not touch the helper that is running now; nobody may stop, restart or signal it. The list of rules that park a model is not changed: changing that list is the owner's choice and is not part of this work.

## What it delivers

In `local-gateway-alias-proxy.py`:

1. **"Not found" rule (line 994).** The answer "retired model" from the rule check is dropped when the request is not a message request. The "is this a message request" test already exists inline at line 1142; it moves into one small method used in both places. The rule list (`SWITCH_RULES`, lines 400-418) and the rule check itself are not edited; all other rules still apply to every path.
2. **Length header (line 684).** A `Content-Length` that is not a number, or is below zero, gets a 400 answer before the body is read, and nothing is forwarded.
3. **Lock (lines 781-782, 808-809).** The count is read under the lock and the log line is written after it. The call that does nothing (`log_message`, line 602) is removed from there.
4. **Model list (lines 789-797).** The gateway's reply, including the body of an error reply, is read completely before anything is sent. A complete gateway error is passed on with its status, as today. A gateway that is unreachable or cuts the reply off gives a readable 502.
5. **Port in use (line 1176).** The check uses `errno.EADDRINUSE` instead of a macOS-only number, so the message also appears on Linux. The advice to kill whatever holds the port is removed, because the launcher's own rule is never to stop another helper.

In `models.py`:

6. Line 162: the type of `aliases` is checked before a list is made of it, so a wrong type returns a problem text and never raises.
7. Line 1052: a `--wait` value from 0 up to the platform's maximum is accepted; anything else gives one warning line and the default of 2 seconds.
8. Lines 1198 and 1204: a port that is not a number gives one line on stderr and exit 2.

## Acceptance checks

- Each of the seven faults gives a readable answer or line, with no error dump and no dropped connection.
- The diff shows no change inside `SWITCH_RULES`.
- Which model answers a message request does not change for any gateway reply.
- The new tests were seen failing on the unfixed code for the finding's own reason. `tests/unit/test_ccsession_tiers.py` passes, then `make lint`, then `make sync-dev && make verify-sync`. A failure in that file counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset, because the file reads the running session's settings.

## Failing-first tests

All in `tests/unit/test_ccsession_tiers.py`, using its existing fixture that starts the real helper on a free port in front of a made-up gateway. No test talks to the running helper.

| Test | Asserts | On the unfixed code |
|---|---|---|
| `test_a_404_on_a_token_count_does_not_park_the_model` | A "not found" answer on the token-count path is passed back; the next message request still reaches the same model first | fails |
| `test_bad_content_length_gets_400` | `abc` and `-1` each get a 400 within a short time limit; the gateway saw no call; no request is left counted as active; one case sends a short body with the headers and still gets the 400 | fails |
| `test_model_refresh_logs_outside_the_lock` | With the log call blocked, another thread can still take the lock; every wait has a limit and nothing rests on a sleep alone | fails |
| `test_model_list_says_the_gateway_is_unreachable` | Four cases each give 502 with "gateway unreachable" in valid JSON: closed port, a success reply cut off, an error reply whose body is cut off, an injected timeout | fails |
| `test_port_in_use_is_reported` | Started on a port already in use: exit 1, "already in use", no error dump, no `kill` in the output | fails |
| `test_validate_rejects_wrong_alias_types` | `null`, `5` and `true` each return a text | fails |
| `test_bad_numbers_give_one_line` | `--wait` with `abc`, `nan`, `inf`, `-1` and `1e300` exits 0 with a warning; a non-numeric port exits 2. The model data address points at a local test server | fails |
| Guards | A "not found" answer on a message request still moves to the next model; a 401 from the gateway is still a 401; other wrong alias forms are still refused and valid ones accepted; `--wait 0` and `--wait 2` give no warning | pass before and after |

## Needs first

Nothing in code. Sub-issue 1 is merged first by policy.

## May run in parallel with

All four other sub-issues. It shares no source file and no test file with any of them.

## Size

About 3.25 hours of the issue's own estimate, plus the tests above. Well under 8 hours.

## Out of scope

Any change to the list of rules that park a model. Not known and to be checked in this item's plan: whether the real gateway ever answers "not found" on a side path, and how the client reacts when a token count gets that answer passed back. The fix is right either way. Known limit: a message request whose path does not end in `/v1/messages` would no longer switch models on "not found"; no such form exists in the code today.

## Revision 1

- Replaces package: TASK-WF-plan05GatewayHel-20261226-040709 (archived under .dev/tasks/archive/TASK-WF-plan05GatewayHel-20261226-040709/)
- Review report: .dev/reflect/pre-TASK-WF-plan05GatewayHel-20261226-040709-20261226041517/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan05GatewayHel-20261226-050209 (archived under .dev/tasks/archive/TASK-WF-plan05GatewayHel-20261226-050209/)
- Review report: .dev/reflect/pre-TASK-WF-plan05GatewayHel-20261226-050209-review2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
