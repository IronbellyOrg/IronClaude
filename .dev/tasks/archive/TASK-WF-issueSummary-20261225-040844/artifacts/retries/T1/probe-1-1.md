6d2603299ea5e7a43321c58515148b7c208cd50b

## family escape-wait
defect form: a wait that measures quiet time from an old last-output time returns at once, so nothing after an Escape was waited for and the Escape statements in the findings were not observed.
command: grep -n -e wait_quiet tests/skills/api_retry_hang_harness.py tests/skills/test_api_retry_hang_harness.py
before:
tests/skills/api_retry_hang_harness.py:351:    def wait_quiet(self, quiet_s: float, cap_s: float) -> bool:
tests/skills/api_retry_hang_harness.py:545:        session.wait_quiet(3.0, 60.0)
tests/skills/api_retry_hang_harness.py:572:            session.wait_quiet(3.0, 30.0)
tests/skills/api_retry_hang_harness.py:631:            settled = session.wait_quiet(5.0, 30.0)
tests/skills/api_retry_hang_harness.py:661:        session.wait_quiet(3.0, 30.0)
after:
tests/skills/api_retry_hang_harness.py:351:    def wait_quiet(self, quiet_s: float, cap_s: float) -> bool:
tests/skills/api_retry_hang_harness.py:547:        session.wait_quiet(3.0, 60.0)
tests/skills/api_retry_hang_harness.py:574:            session.wait_quiet(3.0, 30.0)
tests/skills/api_retry_hang_harness.py:633:            settled = session.wait_quiet(5.0, 30.0)
tests/skills/api_retry_hang_harness.py:668:        session.wait_quiet(3.0, 30.0)
tests/skills/test_api_retry_hang_harness.py:157:def test_wait_quiet_counts_from_the_call_not_from_old_output():
tests/skills/test_api_retry_hang_harness.py:161:    assert session.wait_quiet(0.4, 5.0) is True
coupled sites: every capture and result file under tests/skills/fixtures/api_retry_hang/ (written by the faulty run); the Escape, settle and side-effect lines of artifacts/t1-escape-reaction.md (lines 11, 22-25, 39); tests/skills/fixtures/api_retry_hang/PROVENANCE.md line 16 (says the after-Escape capture is byte-identical).

## family run-end
defect form: the end of a run is only looked for after a first retry record, so a run the client ended without any retry record is reported as not ended.
command: grep -n -e client_ended_run tests/skills/api_retry_hang_harness.py tests/skills/test_api_retry_hang_harness.py tests/skills/fixtures/api_retry_hang/error-result.json tests/skills/fixtures/api_retry_hang/silent-result.json
before:
tests/skills/api_retry_hang_harness.py:491:        "client_ended_run": _kind(run_end) if run_end else None,
tests/skills/api_retry_hang_harness.py:492:        "client_ended_run_after_first_retry_seconds": (
tests/skills/api_retry_hang_harness.py:647:            if interrupted or result["hang"]["client_ended_run"]:
tests/skills/test_api_retry_hang_harness.py:133:    assert hang["client_ended_run"] is None
tests/skills/test_api_retry_hang_harness.py:136:    assert ended["client_ended_run"] == "assistant"
tests/skills/fixtures/api_retry_hang/error-result.json:221:    "client_ended_run": null,
tests/skills/fixtures/api_retry_hang/error-result.json:222:    "client_ended_run_after_first_retry_seconds": null,
tests/skills/fixtures/api_retry_hang/silent-result.json:118:    "client_ended_run": null,
tests/skills/fixtures/api_retry_hang/silent-result.json:119:    "client_ended_run_after_first_retry_seconds": null,
after:
tests/skills/api_retry_hang_harness.py:490:        "client_ended_run": _kind(run_end) if run_end else None,
tests/skills/api_retry_hang_harness.py:491:        "client_ended_run_after_prompt_seconds": (
tests/skills/api_retry_hang_harness.py:494:        "client_ended_run_after_first_retry_seconds": (
tests/skills/api_retry_hang_harness.py:653:            if interrupted or result["hang"]["client_ended_run"]:
tests/skills/test_api_retry_hang_harness.py:135:    assert hang["client_ended_run"] is None
tests/skills/test_api_retry_hang_harness.py:138:    assert ended["client_ended_run"] == "assistant"
tests/skills/test_api_retry_hang_harness.py:153:    assert hang["client_ended_run"] == "assistant"
tests/skills/test_api_retry_hang_harness.py:154:    assert hang["client_ended_run_after_prompt_seconds"] == 181.0
tests/skills/fixtures/api_retry_hang/error-result.json:221:    "client_ended_run": "assistant",
tests/skills/fixtures/api_retry_hang/error-result.json:222:    "client_ended_run_after_prompt_seconds": 180.2,
tests/skills/fixtures/api_retry_hang/error-result.json:223:    "client_ended_run_after_first_retry_seconds": null,
tests/skills/fixtures/api_retry_hang/silent-result.json:118:    "client_ended_run": null,
tests/skills/fixtures/api_retry_hang/silent-result.json:119:    "client_ended_run_after_prompt_seconds": null,
tests/skills/fixtures/api_retry_hang/silent-result.json:120:    "client_ended_run_after_first_retry_seconds": null,
coupled sites: tests/skills/fixtures/api_retry_hang/run.json (same values); the second-Escape decision at harness line 647.

## family finding-report
defect form: the findings file says findings were reported to the coordinator and cites no message.
command: grep -n -i -e coordinator .dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md
before:
3:Run by the coordinator on 2026-12-25, 04:41 to 05:22 UTC, exit code 0 (coordinator message msg_572a0a574531), with Claude Code 2.1.358. The executor's launch guard refused to start the process, so the coordinator ran the one named command. Every statement below is read from the files in `tests/skills/fixtures/api_retry_hang/`; nothing is from expectation.
34:## Findings reported to the coordinator
after:
3:Run by the coordinator on 2026-12-25 with Claude Code 2.1.358, exit code 0 (coordinator message msg_a8ba2ed2b6a0). The file times put the run at 05:41 to 06:21 UTC; the coordinator's message gives 05:44 as its start. The executor's launch guard refused to start the process, so the coordinator ran the one named command. This is the second run: the first one (04:41 to 05:22 UTC, coordinator message msg_572a0a574531) was made with two harness faults that review r1-1 found (`./retries/T1/review-1.md`), and its captures were overwritten by this run. Every statement below is read from the files in `tests/skills/fixtures/api_retry_hang/`; nothing is from expectation.
26:- Resume prompt after the switch to `answer`: answered. The typed resume prompt was appended to the prompt text that Escape had put back, so the user record at 06:21:53.066 reads `Reply with the single word OK.[coordinator] The model request was stuck in a retry and was interrupted. Continue the task you were doing.` and the assistant record with model `claude-opus-5-6` follows at 06:21:53.103 (`silent-final.jsonl`). No character of the resume prompt was lost.
40:The coordinator asked (message msg_049cbe5f60be) for the rule "repeated `api-request` records with no reply between them" to be run read-only over normal session logs and for the false marks to be counted. The script is `./false-mark-count.py`; its output is `./false-mark-count-30d.txt` (session logs changed in the last 30 days) and `./false-mark-count-helpers-3d.txt` (helper logs changed in the last 3 days). It reads only `type`, `timestamp`, `querySource`, `version`, `isSidechain` and `message.model`, and writes nothing.
49:## Findings reported to the coordinator
57:5. One thing the logs do show, outside the approved plan: the hung session wrote a new `api-request` record about every 305 to 341 seconds with no assistant or user record between them, and the slow healthy reply wrote exactly one. The coordinator passed on the Decide tool's answer to replan detection on that (message msg_049cbe5f60be); it is not built under this plan.
coupled sites: none.

## family slow-mark
defect form: a scenario section does not say whether its capture reaches the mark.
command: grep -n -i -e 'reaches the mark' .dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md
before:
10:- Reaches the mark under the test of Task 3: no. The log holds no retry record, and the turn ended after 181 seconds, far under 900.
20:- Reaches the mark under the test of Task 3: no. This is a real hang of 40 minutes, and the log holds no retry record, so the fixed test of Task 3 does not see it.
after:
10:- Reaches the mark under the test of Task 3: no. The log holds no retry record, and the turn ended after 180.2 seconds, far under 900.
20:- Reaches the mark under the test of Task 3: no. This is a real hang of 40 minutes, and the log holds no retry record, so the fixed test of Task 3 does not see it.
35:- Reaches the mark under the test of Task 3: no. The log holds no retry record.
coupled sites: none.
