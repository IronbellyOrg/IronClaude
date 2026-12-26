e99de774bf9f0c85b1ba474f74214db7fa94ae07
family: count-error
defect form: a gateway request count related to the logged attempts by division only
command: grep -n -F -e requests reached the gateway .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md
before:
  .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:15:- Gateway requests: 33 requests reached the gateway before the switch (`error-result.json`) and the log accounts for 11 attempts, which is three requests per logged attempt. Why the client sends three was not identified.
  .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:23:- Gateway requests: 16 requests reached the gateway before the switch and the log holds 8 `api-request` records, which is two requests for every one of the eight logged attempts (`silent-result.json`). [line cut here]
coupled sites: line 23 (the `silent` scenario) states the same kind of relation; there 14 of 16 requests are followed by a later record and the last pair by none, which fits two per attempt, so it stays
after: 15:- Gateway requests: 33 requests reached the gateway before the switch (`error-result.json`) and the log holds 11 `api-request` records. Of the 33, 22 are followed by a later log record and 11 are followed by none (`ended_by` reads `no record before the capture ended`), so those 11 reached the gateway after the client's error notice, which is the last record of the log. The files do not show which request belongs to which logged attempt, nor what the 11 late requests were.
after: 23:- Gateway requests: 16 requests reached the gateway before the switch and the log holds 8 `api-request` records, which is two requests for every one of the eight logged attempts (`silent-result.json`). Why the client sends two was not identified. The result file keeps no request times, only the seconds from each request to the next log record.

family: launcher-guard
defect form: the launcher check looks for the word node anywhere in the first 64 bytes
command: grep -n -F -e b"node" tests/skills/api_retry_hang_harness.py tests/skills/test_api_retry_hang_harness.py
before:
  tests/skills/api_retry_hang_harness.py:728:    if head[:2] == b"#!" and b"node" not in head:
coupled sites: the test of the refusal in the test file gains a shell launcher whose text names node
after: tests/skills/api_retry_hang_harness.py:729:    if head[:2] == b"#!" and b"node" not in head.split(b"\n", 1)[0]:

family: record-kinds
defect form: a list of record kinds the log gained that leaves out api-request-blob
command: grep -n -F -e Record kinds the log gained .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md
before:
  .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:9:- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request`, `assistant` (`error-result.json`, `error-session.jsonl`).
  .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:19:- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request` (`silent-result.json`, `silent-session.jsonl`).
  .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:33:- Record kinds the log gained: `user`, `attachment`, `api-request-shape`, `api-request`, `assistant`, `system/turn_duration` (`slow-result.json`). [line cut here]
coupled sites: none outside the three listed lines
after: 9:- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant` (`error-session.jsonl`; `error-result.json` lists the same kinds without `api-request-blob`, because that record has no timestamp).
after: 19:- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request` (`silent-session.jsonl`; `silent-result.json` lists the same kinds without `api-request-blob`, because that record has no timestamp).
after: 33:- Record kinds the log gained: `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`slow-session.jsonl`; `slow-result.json` lists the same kinds without `api-request-blob`, because that record has no timestamp). No retry record, although the first request got HTTP 500.

family: source-claim
defect form: a sentence that says every statement of the file is read from the capture folder
command: grep -n -F -e Every statement .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md
before:
  .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t1-escape-reaction.md:3: [long line; it held] Every statement below is read from the files in `tests/skills/fixtures/api_retry_hang/`; nothing is from expectation.
coupled sites: none
after: 3:Run by the coordinator on 2026-12-25 with Claude Code 2.1.358, exit code 0 (coordinator message msg_a8ba2ed2b6a0). The file times put the run at 05:41 to 06:21 UTC; the coordinator's message gives 05:44 as its start. The executor's launch guard refused to start the process, so the coordinator ran the one named command. This is the second run: the first one (04:41 to 05:22 UTC, coordinator message msg_572a0a574531) was made with two faults in the test program that the first review of this work found (`.dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/retries/T1/review-1.md`), and its captures were overwritten by this run. Every statement in the three scenario sections below is read from the files in `tests/skills/fixtures/api_retry_hang/`; nothing is from expectation. The count section is read from the two count outputs it names, and the last section rests on the coordinator messages it names and on session logs of earlier runs on this host.
