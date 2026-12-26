---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan05GatewayHel-20261226-051104
version: "1"
priority: Low
created_date: "2026-12-26"
---

# Local gateway helper and model data: bad input gets an answer instead of a failure

Source: ./source.md
Goal: Each of the seven faults named in the source (findings C-0778 to C-0784) ends in a readable answer or one plain line, with no error dump and no dropped connection, and which model answers a message request does not change for any gateway reply.

## Constraints

- Only these three files change: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` (the helper), `src/superclaude/skills/ccsession-tag/models.py` and `tests/unit/test_ccsession_tiers.py`. The launcher `src/superclaude/skills/ccsession-tag/ccsession` and the README are not edited. Follow-up (R2:M5): README line 738 will be untrue for a retired model on a token count.
- No line inside `SWITCH_RULES` (helper lines 400 to 418) and no line of `switch_reason` (helper lines 433 to 441) changes. Changing the list of rules that park a model is the owner's choice and is out of scope.
- The helper that is running on this machine is never stopped, restarted, signalled or asked anything. Every test starts its own helper on a free port in front of a made-up gateway (fixture `shim`, `tests/unit/test_ccsession_tiers.py` line 993), or loads the helper in the test process with `runpy.run_path` as the file already does (for example line 1634).
- Nothing is installed: no `superclaude install`, nothing under `~/.claude/skills/ccsession-tag` is edited. Tests use `tmp_path` for every file and cache folder (`XDG_CACHE_HOME`), never the real home folder.
- Every new test is run once on the code before its fix, and that run is kept as proof that it fails for the finding's own reason. Guard tests pass before and after.
- While building, only `tests/unit/test_ccsession_tiers.py` is run (the machine is busy).
- Not known (M1): whether the real gateway ever answers "not found" on a side path. Checking that takes a request to the real gateway, which this plan does not make. How the client reacts when a token count gets that answer passed back can be checked without one, against a made-up gateway: Task 8 does it. The source says the fix is right either way. The real-gateway half stays on the follow-up list.
- Known limit, from the source: a message request whose path does not end in `/v1/messages` would no longer switch models on "not found"; no such form exists in the code today.

## Phase 1: Model data (models.py)

## Task 1: Check the type of `aliases` before a list is made of it

File: `src/superclaude/skills/ccsession-tag/models.py`, function `validate` (line 147). Line 162 builds `[name] + list(p.get("aliases", []))` before line 163 checks the value with `_ids`, so `null`, `5` and `true` raise `TypeError`. Read the value once, check it with `_ids(aliases, 10)` first, and only then build the set of names used for the duplicate check; the returned text stays `profile '<name>' has invalid or duplicate aliases`.

Tests, in `tests/unit/test_ccsession_tiers.py`, on a copy of the data in `src/superclaude/skills/ccsession-tag/ccsession-models.json` with the `aliases` of one profile replaced:

- `test_validate_rejects_wrong_alias_types`, one case each for `None`, `5` and `True`: `models.validate` returns a non-empty text and does not raise.
- A guard test: `"x"`, `{}`, `[None]` and `[[1]]` each return a non-empty text; a profile without the key and one with `[]` return an empty text.

Acceptance criteria:
- `validate` returns the text for `None`, `5` and `True`; its two callers `_read` (line 217) and `_fetch` (line 260) are unchanged and still receive a text.
- The first run of `test_validate_rejects_wrong_alias_types` on the unchanged code fails with `TypeError` in all three cases; its summary is in `./artifacts/t1-failing-run.md`. The guard test passes on the unchanged code.
- After the change both tests pass; summary in `./artifacts/t1-test.md`.

## Task 2: Give one plain line for a bad number on the command line

File: `src/superclaude/skills/ccsession-tag/models.py`, function `main` (line 1049).

- Line 1052 (`refresh --wait <value>`): accept a value that parses as a number and lies from 0 up to `threading.TIMEOUT_MAX` (`threading` is already imported, line 51). For anything else (text, `nan`, `inf`, a negative number, a number above the maximum) print one warning line on stderr that names the value and says 2 seconds are used, and continue with 2.0. The exit code stays 0, because a launch should still look for new model data. `--wait 0` is valid and means do not wait.
- Line 1198 (`shim-upstream-check <url> <port>`) and line 1204 (`shim-port <port>`): a port that is not a whole number prints one line on stderr that names the value and returns 2. A port has no safe default.

Callers that must keep working, not edited: the launcher runs `refresh --wait` at `ccsession` lines 2414 and 2480, `shim-upstream-check` at line 1308 and `shim-port` at line 2494; valid values behave as before.

Tests, in `tests/unit/test_ccsession_tiers.py`, each running `models.py` as a program with `_allowed_env()`, `XDG_CACHE_HOME` in `tmp_path` and `CCSESSION_MODELS_URL` pointing at a local test server started by the test:

- `test_bad_numbers_give_one_line`, one parametrized case per value (R2:M11): `refresh --wait` with `abc`, `nan`, `inf`, `-1` and `1e300` each exit 0 with exactly one warning line on stderr and no `Traceback`; `shim-port abc` and `shim-upstream-check <url> abc` each exit 2 with one line on stderr and no `Traceback`. The test server waits half a second, then serves a valid copy of the model data; each bad `--wait` value has its own empty cache folder and must end with `models.json` in it, so a wait of 0 fails (R2:M3).
- A guard test: `refresh --wait 0` and `refresh --wait 2` exit 0 with no warning line.

Acceptance criteria:
- The seven bad values behave as the test says; the two valid waits give no warning.
- The first run of `test_bad_numbers_give_one_line` on the unchanged code fails in every bad case (a `Traceback` for `abc`, `nan`, `inf`, `1e300` and the two ports; no warning line for `-1`) (R2:M11); summary in `./artifacts/t2-failing-run.md`. The guard test passes on the unchanged code.
- After the change both tests pass; summary in `./artifacts/t2-test.md`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/models.py:1049

## Phase 2: Requests through the helper

## Task 3: Answer 400 for a bad length header

File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, method `Handler._post` (line 683). Line 684 runs `int()` on the `Content-Length` header, so text raises and the connection is dropped, and a negative number is passed to `rfile.read`. Before the body is read: a value that `int()` refuses (text, or a number with thousands of digits, which raises the same error) or that is below zero gets a 400 through `self._send_error_json` (line 833) with type `invalid_request_error` and a message that names the header, and nothing is forwarded. A missing or empty header still means an empty body, and zero is valid. Follow-up, not done here (R2:M8): a very large positive length passes both checks and may still get no answer (read from the code, not run).

Tests, in `tests/unit/test_ccsession_tiers.py`, using the fixture `shim` and a raw socket with a short timeout:

- `test_bad_content_length_gets_400`: `Content-Length: abc` and `Content-Length: -1` each receive a status line with 400 and a JSON error body within the time limit; `gateway.calls` is empty; the health report at `/__ccsession_shim` then shows `"active": 0`. One of the cases sends a short body in the same write as the headers and still receives the 400.

Acceptance criteria:
- Both values get the 400 and the gateway sees no call; a request with a valid length is forwarded as before (the existing tests that use `_ask`, line 1035, still pass).
- The first run of the test on the unchanged code fails because no 400 arrives; summary in `./artifacts/t3-failing-run.md`.
- After the change the test passes; summary in `./artifacts/t3-test.md`.
- Known limit, to be stated in the pull request text: a client that sends a large body with a bad length may see the connection close before it reads the answer.

## Task 4: Park a model for "not found" only on a message request

Depends on: Task 3

File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`.

- Add one small method to `Handler` that says whether the current request is a message request: the path of `self.path`, without its query, ends in `/v1/messages`. This is the test now written inline in `Handler._stream` (lines 1139 to 1143); `_stream` uses the method instead.
- In `Handler._forward_tier` (line 888), right after line 994 computes `reason`: when the reason is the text of the "not found" rule (`retired model`, `SWITCH_RULES` line 412) and the request is not a message request, drop the reason. The reply then takes the existing path for an error that is not a switch error and is passed back unchanged, and the model is not parked.
- `switch_reason` has one caller, this call site; it is still called for every path, every other rule still applies to every path, and model names are still translated on side paths.

Tests, in `tests/unit/test_ccsession_tiers.py`, using the fixture `shim`:

- `test_a_404_on_a_token_count_does_not_park_the_model`: the gateway answers the first request for `muse-spark-1.3` with `(404, b'{"error":{"type":"not_found_error"}}')` and later ones normally. A POST to `/v1/messages/count_tokens` naming `claude-gw-tier2` gets that 404 back, and the gateway was called once, for `muse-spark-1.3`. A following message request for `claude-gw-tier2` gets 200 and reaches `muse-spark-1.3` first.
- A guard test, two cases that each move to the next model (`grok-4.7` answers): the same 404 on `/v1/messages?beta=true`, and `COOLING` (line 832, a 429) on `/v1/messages/count_tokens` (R2:M2).
- The existing `test_every_switch_rule_moves_to_the_next_model` (line 1215) is not edited and still passes with all its cases.

Acceptance criteria:
- A "not found" answer on the token-count path is passed back and parks nothing; on a message request it still moves to the next model.
- A comparison of `SWITCH_RULES` and `switch_reason` before and after shows no changed line.
- The first run of the new test on the unchanged code fails because the request moves to `grok-4.7` and `muse-spark-1.3` is skipped afterwards; summary in `./artifacts/t4-failing-run.md`. The guard test passes on the unchanged code.
- After the change the new test, the guard test and the existing rule test pass, and the existing agent-line tests that rest on the moved path test (`test_no_agent_line_for_a_token_count_or_a_refused_request`, line 5101) pass; summary in `./artifacts/t4-test.md`.

## Phase 3: Model list and lock

## Task 5: Give a readable 502 when the model list cannot be fetched

Depends on: Task 4

File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, method `Handler._handle_models` (line 786; one call site, `Handler.do_GET` line 651). Today a gateway that cannot be reached raises out of line 790, and the body of an error reply is read at line 796 after the status line was already sent. Read the whole reply, including the body of an HTTP error reply, before anything is sent, inside one handler that covers the request and both reads. A complete gateway error is passed on with its status and body, as today. `OSError` or `http.client.HTTPException` before the first byte is sent gives 502 through `self._send_error_json` with type `api_error` and the text of `unreachable_message` (line 73). The branch for the HTTP error stays the inner one, because `urllib.error.HTTPError` is itself an `OSError`. Follow-up, not done here (R2:M9): a complete reply that is valid JSON but not an object still drops the connection.

Tests, in `tests/unit/test_ccsession_tiers.py`:

- `test_model_list_says_the_gateway_is_unreachable`, four parametrized cases (R2:M11), each asserting status 502 and a body that parses as JSON and holds `gateway unreachable`: (a) the helper started by `shim` with `GW_PROXY_UPSTREAM` on a closed port; (b) a made-up gateway that sends a success status with a `Content-Length` larger than the bytes it sends, then closes; (c) the same with an error status; (d) a timeout injected in the test process: the helper loaded with `runpy.run_path` and `urllib.request.urlopen` replaced with `monkeypatch` by a stand-in that raises the timeout error and that the test asserts was called (R2:M10) (the real limit of 10 seconds, line 790, is never waited for). Cases (b) and (c) need the length header: without it a cut-off reply cannot be told from a complete one.
- A guard test: a complete 401 from the gateway on `/v1/models` is still a 401 with the gateway's body, and the existing `test_picker_shows_tiers_and_show_all_adds_env_models` (line 1094) still passes.

Acceptance criteria:
- The four cases give the 502; a complete gateway error keeps its status and body; a good reply is listed as before.
- The first run of the new test on the unchanged code fails in all four cases (no reply, or a status line without a readable body); summary in `./artifacts/t5-failing-run.md`. The guard test passes on the unchanged code.
- After the change both tests pass; summary in `./artifacts/t5-test.md`.

## Task 6: Write the log line after the lock is released

Depends on: Task 5

File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`.

- `Handler._refresh_models` (line 774; one call site, `Handler._post` line 719): lines 781 to 782 call `audit`, which writes to a file, while `_lock` is held. Read the count of `alias_to_real` under the lock and call `audit` after it.
- `Handler._handle_models`: delete lines 808 to 809, a call under the lock to `log_message`, which does nothing (line 602). The method `log_message` itself stays, because the base class calls it for every request.

Test, in `tests/unit/test_ccsession_tiers.py`:

- `test_model_refresh_logs_outside_the_lock`: the helper is loaded in the test process with `runpy.run_path`, pointed at a made-up gateway that lists models. Its `audit` is replaced by a stand-in that sets one event when called and then waits on a second event. `_refresh_models` runs in a thread. Once the first event is set, the test takes `_lock` with a timeout and must get it before the second event is released. The text given to the stand-in starts with `map refreshed: ` (R2:M4). Every wait has a limit, and no assertion rests on a sleep alone.

Acceptance criteria:
- No call that writes a log line runs while `_lock` is held in `_refresh_models` or `_handle_models`.
- The first run of the test on the unchanged code fails because the lock cannot be taken while the stand-in waits; summary in `./artifacts/t6-failing-run.md`.
- After the change the test passes; summary in `./artifacts/t6-test.md`.

## Phase 4: Start of the helper

## Task 7: Report a port that is already in use on every platform

Depends on: Task 6

File: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, start block (line 1155). Line 1176 compares the error number with 48, which is the number only on macOS, so on Linux the error is raised as an error dump. Compare with `errno.EADDRINUSE` (add `import errno` to the imports at lines 29 to 48, in alphabetical order). Print the message that the port is already in use and exit 1, without the line that advises `lsof -ti:<port> | xargs kill` (line 1180): the launcher's own rule is never to stop another helper. This is the only place in the skill that prints that advice.

Test, in `tests/unit/test_ccsession_tiers.py`:

- `test_port_in_use_is_reported`: the test listens on a free port, then starts the helper as a program with `GW_PROXY_PORT` set to that port and `GW_PROXY_UPSTREAM` at a made-up gateway. The helper exits 1 within a time limit; its stderr holds `already in use`, no `Traceback` and no `kill`.

Acceptance criteria:
- The message appears on Linux, the exit code is 1, and the output holds no advice to stop a process.
- The first run of the test on the unchanged code fails because stderr holds a `Traceback`; summary in `./artifacts/t7-failing-run.md`.
- After the change the test passes; summary in `./artifacts/t7-test.md`.
- The whole file `tests/unit/test_ccsession_tiers.py` passes (a failure counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset); then `make lint` passes; then `make sync-dev` followed by `make verify-sync` reports the components in sync. Summary in `./artifacts/t7-gate.md`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1155

## Phase 5: Client check (M1)

## Task 8: See what the client does when a token count gets "not found" (M1)

A one-time check, not a code change: the only repository file written is the evidence file. A throwaway script in a temporary folder starts its own made-up gateway that answers `/v1/messages/count_tokens` with 404 and `{"error":{"type":"not_found_error"}}` and answers message requests normally. The existing `FakeGateway` (`tests/skills/api_error_fake_worker.py` line 108) does not do this: it always answers a token count with 200 (line 144). The script runs the real client program file, not a wrapper (as `_claude_binary` finds it, `tests/skills/test_api_error_recovery_run.py` line 367), with the environment built as `_real_cli_env` does (line 388: dummy key, address of the made-up gateway, temporary settings folder) and `HOME` also set to a temporary folder. Before the result may be recorded as unknown, the script must try an interactive run without `--disable-slash-commands` that sends `/context` (R1:R1; not verified that this counts tokens). The run has a time limit, after which the script stops the client it started and no other process.

Acceptance criteria:
- `./artifacts/t8-client-check.md` shows the token-count request recorded by the made-up gateway and what the client did after the 404 (carried on, retried or stopped). If no token-count request arrived within the time limit, the file says so, lists what was tried and records the client reaction as unknown.
- The same file states that whether the real gateway ever answers "not found" on a side path is unknown, and names the files and folders searched for a recorded reply of that kind.
