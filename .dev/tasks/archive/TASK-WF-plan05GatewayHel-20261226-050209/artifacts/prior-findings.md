```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 67
citations_revalidated: 67
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the review of the plan for issue 1779, part 05 (the local gateway helper and its model data give a readable answer for bad input instead of failing). Two independent reviewers read the plan against the part's text and the code it changes, their reports were debated and merged, and every file-and-line reference was re-read.
What each answer does: No answer needed. The plan fails this review on one point; that point is repaired automatically on a copy of the plan, and the repaired plan is reviewed again.
Risks: Nobody ran the helper, the model data program or the tests, so what the unchanged code does in each finding was traced by reading. One small check was run before the review: how a thread wait reacts to `nan`, `inf`, `1e300` and `-1` on Python 3.11 (finding M11). The second reviewer ran on another model than the one it was pinned to. The debate's judge made both scoring passes in one sitting, and gave both sides lines 452-482 and 526 of the parent design before round 2.

> **Citation budget: sampled mode**
> - `citations_revalidated: 67` : every citation was re-read (the sample is the whole set).
> - `citations_dropped: 1`
> - `citations_dropped_extrapolated: 0`
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Verdict

**FAIL.** 10 findings: 1 blocking, 8 medium, 1 note; 1 finding of the second reviewer was dropped. Plan reviewed: `.dev/tasks/to-do/TASK-WF-plan05GatewayHel-20261226-040709/TASK-WF-plan05GatewayHel-20261226-040709.md` (sha256 3aa222aeb7e31921e0bea88ac9ff64eaf96e9c0fa1850f3cbbcaf24b456e28ba). Spec: `source.md` in the same folder (sha256 65ed5882ebdaf779edc64818b4102b58f7c02ed1f70629a9352294602b74b125).

Coverage: the source has no labelled requirement ids, so parsed coverage is undefined. Of 34 inferred requirement rows the word matcher mapped 24 to a task (union coverage 0.71); 9 of the other 10 were found in the plan by hand, and 1 (INF-033) is named in the plan but not carried out (finding M1). The labelling is sparse (`parsed-sparse`), which forced the second tier.

## Findings

Ids M1 to M9 and their grades follow the merged card `adversarial/merged-verdict.md`. M10 and M11 are the two items of the debate's search for unstated assumptions that belong to no reviewer finding (INV-006 and INV-007 in `adversarial/adversarial/invariant-probe.md`); that search graded them MEDIUM and the two sides did not debate them. Short names: plan and source as above; helper = `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`; models = `src/superclaude/skills/ccsession-tag/models.py`; tests = `tests/unit/test_ccsession_tiers.py`; README = `src/superclaude/skills/ccsession-tag/README.md`; design = `.dev/issues/1779/design-spec.md`.

| Id | Grade | Finding | Citations |
|---|---|---|---|
| M1 | Blocking (Missing) | The source hands two checks to this plan: whether the real gateway ever answers "not found" on a side path, and how the client reacts when a token count gets that answer passed back. The plan makes neither and says neither can be checked without a request to the real gateway. That reason is false for the client: the repository already runs the real client program against a made-up gateway. That existing gateway always answers a token count with 200, so the check needs a made-up gateway of its own that answers it with 404. Correction: correct the reason, add one bounded client check against such a gateway (real program file, temporary home and settings folder, dummy key, proof that a token-count request arrived, result saved to a file), and state the real-gateway half as unknown with what was searched. No code task changes. | source.md:63; plan:25; tests/skills/test_api_error_recovery_run.py:409-432; design:526 (dropped by the evidence validator: tests/skills/api_error_fake_worker.py:141-144, cited for a settable 404 that the lines do not show) |
| M2 | Medium: | No planned test shows that the other rules that move a request to the next model still apply on side paths; code that drops every such reason for requests that are not message requests would pass. Correction: one guard test in Task 4, a "cooling down" 429 on the token-count path still moves to the next model, before and after the change. | source.md:15; plan:88; plan:92-94; tests:1215 |
| M3 | Medium: | The test for a bad `--wait` value never proves the 2-second default; code that warns and then waits 0 seconds would pass. Correction: the local test server answers after a short delay, each bad value gets its own empty cache folder, and the test asserts that the model data file was written there. | source.md:24; plan:48; plan:55; models:301-319 |
| M4 | Medium: | The lock test accepts any log call, and `_refresh_models` logs "map refresh failed" from its catch-all outside the lock, so a broken success path would pass. Correction: the test also asserts that the text given to the stand-in starts with `map refreshed: `. | plan:131; helper:783-784 |
| M5 | Medium: | README line 738 lists a retired or unrouted model among the errors that switch immediately; after Task 4 that is untrue for a retired model on a token count, and the plan leaves the README unedited. Correction: one constraint line that names the README sentence as a follow-up (the parent design gives the README to part 02 and this part shares no source file with the others). | README:738; plan:19; plan:87 |
| M6 | Note: | The plan's limit for a large body with a bad length (the connection may close before the answer is read) reads as a conflict with "no dropped connection", but it is the parent design's own limit and the source orders the 400 before the body is read and tests only a short body. The plan does not say where the limit comes from. | plan:78; source.md:16; source.md:41; design:477 |
| M8 | Medium: | A positive but very large length value passes Task 3's two checks; reading the body then waits for data that never comes or fails, and no readable answer is sent (read from the code, not run). The source names only "not a number, or is below zero". Correction: name an upper limit in Task 3 or list it as follow-up. | helper:684-685; plan:68 |
| M9 | Medium: | A model list reply that is valid JSON but not an object raises an error that `except ValueError` does not catch, so the connection drops. The source names only an unreachable gateway and a cut-off reply. Correction: pass such a reply on unchanged in Task 5 or list it as follow-up. | helper:798-802; plan:108 |
| M10 | Medium: | The injected-timeout case of Task 5 asserts only 502 and "gateway unreachable", which a refused connection to the helper's default address also gives (when nothing listens there), and the plan does not say how the stand-in reaches a helper loaded with `runpy.run_path` (the existing test patches through a function's globals). The case can pass without its stand-in being used. Correction: assert that the stand-in was called, or that the injected error text is in the reply. | plan:112; helper:53; tests:1576 |
| M11 | Medium: | Tasks 2 and 5 each name one test for several cases and do not say that each case is a separate run; a single test stops at the first failure, while the plan asks to see every case fail on the unchanged code. Task 2 also states the wrong reason for three values: `nan`, `inf` and `1e300` stop the unchanged program with an error dump too (in the thread wait of models line 308; observed on Python 3.11), and only `-1` is silent. Correction: one parametrized case per value, and the failing-run sentence corrected. | plan:55; plan:112; plan:117; plan:60 |

Dropped: the second reviewer's F3, merged id M7 (this review's coverage matrix has no row for "Sub-issue 1 is merged first by policy"). The matrix is an artifact of this review, and part 01 is merged.

Grades that changed in the debate: the first reviewer's three blocking findings (M2, M3, M4) went to Medium, because the plan orders the right behaviour and only its proof is missing; the second reviewer's blocking finding on the large body (M6) went to Note after the parent design's limit was read; the deferred check (M1) went from Medium to blocking on the first reviewer's side. One debate point stayed open (whether the plan's reason holds for the real-gateway half of M1); it changes no grade. The search for unstated assumptions left no HIGH item open; three of its five MEDIUM items are folded into the corrections of M1 and M3.

Two points of the first single-reader pass were not taken up by the reviewers and are not counted: the Task 7 test does not say that the helper it starts runs with the short allowed environment of the test file (plan line 148 against the plan's own rule at line 22), and the Task 3 test must read the reply to its end before it asks for the health report (plan line 72). Both are follow-up candidates for the build.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "merging does not touch the helper that is running now; nobody may stop, restart or signal it." | source.md:9 | none by the matcher (0.22); in the plan at plan line 21 (Constraints) |
| INF-002 | "The answer "retired model" from the rule check is dropped when the request is not a message request." | source.md:15 | Task 4 (0.78) |
| INF-003 | "it moves into one small method used in both places." | source.md:15 | none by the matcher (0.50); in the plan at plan line 86 (Task 4) |
| INF-004 | "The rule list (`SWITCH_RULES`, lines 400-418) and the rule check itself are not edited; all other rules still apply to every path." | source.md:15 | Task 4 (0.60) |
| INF-005 | "A `Content-Length` that is not a number, or is below zero, gets a 400 answer before the body is read, and nothing is forwarded." | source.md:16 | Task 3 (1.00) |
| INF-006 | "The count is read under the lock and the log line is written after it." | source.md:17 | Task 6 (0.83) |
| INF-007 | "The call that does nothing (`log_message`, line 602) is removed from there." | source.md:17 | Task 6 (0.71) |
| INF-008 | "The gateway's reply, including the body of an error reply, is read completely before anything is sent." | source.md:18 | Task 5 (0.89) |
| INF-009 | "A complete gateway error is passed on with its status, as today." | source.md:18 | Task 5 (1.00) |
| INF-010 | "A gateway that is unreachable or cuts the reply off gives a readable 502." | source.md:18 | Task 5 (0.75) |
| INF-011 | "The check uses `errno.EADDRINUSE` instead of a macOS-only number, so the message also appears on Linux." | source.md:19 | none by the matcher (0.56); in the plan at plan line 144 (Task 7) |
| INF-012 | "The advice to kill whatever holds the port is removed, because the launcher's own rule is never to stop another helper." | source.md:19 | Task 7 (0.86) |
| INF-013 | "the type of `aliases` is checked before a list is made of it, so a wrong type returns a problem text and never raises." | source.md:23 | none by the matcher (0.55); in the plan at plan line 32 (Task 1) |
| INF-014 | "a `--wait` value from 0 up to the platform's maximum is accepted; anything else gives one warning line and the default of 2 seconds." | source.md:24 | Task 2 (0.80) |
| INF-015 | "a port that is not a number gives one line on stderr and exit 2." | source.md:25 | Task 2 (0.86) |
| INF-016 | "Each of the seven faults gives a readable answer or line, with no error dump and no dropped connection." | source.md:29 | none by the matcher (0.50); in the plan at plan line 15 (Goal) |
| INF-017 | "The diff shows no change inside `SWITCH_RULES`." | source.md:30 | Task 4 (0.60) |
| INF-018 | "Which model answers a message request does not change for any gateway reply." | source.md:31 | Task 4 (0.88) |
| INF-019 | "The new tests were seen failing on the unfixed code for the finding's own reason." | source.md:32 | none by the matcher (0.44); in the plan at plan line 23 (Constraints) |
| INF-020 | "`tests/unit/test_ccsession_tiers.py` passes, then `make lint`, then `make sync-dev && make verify-sync`." | source.md:32 | Task 7 (0.86) |
| INF-021 | "A failure in that file counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset, because the file reads the running session's settings." | source.md:32 | Task 7 (0.81) |
| INF-022 | "All in `tests/unit/test_ccsession_tiers.py`, using its existing fixture that starts the real helper on a free port in front of a made-up gateway." | source.md:36 | Task 5 (0.62) |
| INF-023 | "No test talks to the running helper." | source.md:36 | none by the matcher (0.50); in the plan at plan line 21 (Constraints) |
| INF-024 | "A "not found" answer on the token-count path is passed back; the next message request still reaches the same model first" | source.md:40 | Task 4 (1.00) |
| INF-025 | "`abc` and `-1` each get a 400 within a short time limit; the gateway saw no call; no request is left counted as active; one case sends a short body with the headers and still gets the 400" | source.md:41 | Task 3 (0.81) |
| INF-026 | "With the log call blocked, another thread can still take the lock; every wait has a limit and nothing rests on a sleep alone" | source.md:42 | Task 6 (0.73) |
| INF-027 | "Four cases each give 502 with "gateway unreachable" in valid JSON: closed port, a success reply cut off, an error reply whose body is cut off, an injected timeout" | source.md:43 | Task 5 (0.79) |
| INF-028 | "Started on a port already in use: exit 1, "already in use", no error dump, no `kill` in the output" | source.md:44 | Task 7 (0.90) |
| INF-029 | "`null`, `5` and `true` each return a text" | source.md:45 | Task 1 (1.00) |
| INF-030 | "`--wait` with `abc`, `nan`, `inf`, `-1` and `1e300` exits 0 with a warning; a non-numeric port exits 2. The model data address points at a local test server" | source.md:46 | Task 2 (0.79) |
| INF-031 | "A "not found" answer on a message request still moves to the next model; a 401 from the gateway is still a 401; other wrong alias forms are still refused and valid ones accepted; `--wait 0` and `--wait 2` give no warning" | source.md:47 | none by the matcher (0.48); in the plan at plan lines 37 (Task 1), 56 (Task 2), 93 (Task 4) and 113 (Task 5) |
| INF-032 | "Any change to the list of rules that park a model." | source.md:63 | Task 4 (0.60) |
| INF-033 | "Not known and to be checked in this item's plan: whether the real gateway ever answers "not found" on a side path, and how the client reacts when a token count gets that answer passed back." | source.md:63 | none by the matcher (0.50); named at plan line 25 (Constraints) but not checked there: finding M1 |
| INF-034 | "Known limit: a message request whose path does not end in `/v1/messages` would no longer switch models on "not found"; no such form exists in the code today." | source.md:63 | none by the matcher (0.41); in the plan at plan line 26 (Constraints) |

All 34 rows survived the evidence validator; none dropped. The one dropped citation is a finding citation of M1.

## How the review ran

- Tier 2, panel engine, template `@wonsol`, anthropic-only: reviewer 1 (analyzer, pinned and observed `claude-sonnet-5-6`), reviewer 2 (qa, pinned `claude-haiku-5-5`, observed in its transcript `gpt-6.1-sol`). `identity_mismatch_suspected: true` for reviewer 2; no claim of verified independence beyond what was observed.
- Calibrator: opus, blind. Tier 1 card 0.82; reviewer 1 card 0.83 (per finding 0.55 to 0.86); reviewer 2 card 0.30 by the calibrator's default for a card that declares no claim type (0.75 read as a document comparison; per finding 0.55 to 0.70).
- Merge: `sc-adversarial-protocol` Mode A, depth standard, two rounds plus the fault check; base variant 1 (reviewer 1, 0.781 against 0.624); convergence 14 of 15 (0.9333); `merge_method: adversarial`; adversarial status success. Both scoring passes were made by the one orchestrator, so they are not two independent judges.
- Evidence validator: 67 of 67 citations re-read, 1 dropped. Citation pre-check of the reviewer cards: 16 checked, 0 flagged.
- Input drift: none; unchanged at report time (tree hash f29356a85fef4623e8531e716da32fa2ebfc6cad7bf9cc38af014d0bb74d1322 at start).
- Not done by this review: the helper, the model data program and the tests were not run.
- One side effect outside the output folder: the debate's scoring step left a Python cache folder at `~/.claude/skills/sc-adversarial-protocol/scripts/__pycache__`. It was left in place.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 67` = 0.00

## Recommendations

### Recommendation R-001: Make the check the source hands to this plan

- **File:** `.dev/tasks/to-do/TASK-WF-plan05GatewayHel-20261226-040709/TASK-WF-plan05GatewayHel-20261226-040709.md` (repaired on a copy, never edited in place)
- **Change:** Correct the reason at plan line 25 and add one bounded client check against a made-up gateway whose token-count answer is a 404, with its result saved to a file; state the real-gateway half as unknown with what was searched (M1).
- **Verifier:** re-review of the repaired plan.
- **Linked deviation(s):** none (pre-execution review); finding M1
- **Priority:** P0

### Recommendation R-002: Close the test gaps and name the follow-ups

- **File:** the same plan
- **Change:** One Medium pass after no blocking finding is open: the side-path guard test (M2), the proof of the 2-second default (M3), the log text assertion (M4), the README follow-up line (M5), the two connection-drop cases as a limit or follow-up (M8, M9), the stand-in assertion of the timeout case (M10), one case per value and the corrected failing-run sentence (M11). M6 is a note and is not repaired.
- **Verifier:** the final review.
- **Linked deviation(s):** none
- **Priority:** P1

## Findings block

```findings-v1
{"id": "M1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "Not known, and not checkable from here without a request to the real gateway, which this work may not make", "refs": ["INF-033"], "claim": "The source hands two checks to this plan (real gateway 404 on a side path; client reaction to a passed-back token-count 404); the plan makes neither, and its reason is false for the client, which a made-up gateway can show.", "origin": "first-review"}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "The existing `test_every_switch_rule_moves_to_the_next_model` (line 1215) is not edited and still passes with all its cases.", "refs": ["INF-002", "INF-004"], "claim": "No planned test shows that the other switch rules still apply on side paths; add one guard test: a cooling-down 429 on the token-count path still moves to the next model.", "origin": "first-review"}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "each exit 0 with exactly one warning line on stderr and no `Traceback`", "refs": [], "claim": "The bad --wait test never proves the 2-second default; the test server answers after a short delay, each bad value gets its own empty cache folder, and the test asserts the model data file was written.", "origin": "first-review"}
{"id": "M4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Its `audit` is replaced by a stand-in that sets one event when called and then waits on a second event.", "refs": ["INF-006", "INF-007"], "claim": "The lock test accepts any log call, including the failure line logged outside the lock; also assert that the stand-in's text starts with 'map refreshed: '.", "origin": "first-review"}
{"id": "M5", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "The launcher `src/superclaude/skills/ccsession-tag/ccsession` and the README are not edited.", "refs": [], "claim": "README line 738 becomes untrue for token counts after Task 4; add a constraint line that names the README sentence as a follow-up.", "origin": "first-review"}
{"id": "M6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Known limit, to be stated in the pull request text", "refs": ["INF-005", "INF-016"], "claim": "The large-body limit does not say that it comes from the parent design.", "origin": "first-review"}
{"id": "M8", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "or that is below zero gets a 400 through `self._send_error_json` (line 833)", "refs": [], "claim": "A positive but very large length value passes Task 3's checks and the connection still drops; name an upper limit in Task 3 or list it as follow-up.", "origin": "first-review"}
{"id": "M9", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A complete gateway error is passed on with its status and body, as today.", "refs": [], "claim": "A model list reply that is valid JSON but not an object still drops the connection; pass it on unchanged in Task 5 or list it as follow-up.", "origin": "first-review"}
{"id": "M10", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "its `urlopen` replaced by one that raises the timeout error", "refs": [], "claim": "The injected-timeout case can pass without its stand-in being used; assert that the stand-in was called or that the injected error text is in the reply.", "origin": "first-review"}
{"id": "M11", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "(a `Traceback` for `abc` and the two ports, no warning line for the others)", "refs": [], "claim": "Several cases sit in one test that stops at the first failure, and the failing-run sentence is wrong for nan, inf and 1e300, which also dump an error on the unchanged code; use one parametrized case per value and correct the sentence.", "origin": "first-review"}
```
