# Results: paid relay suite, one run at the default caps (issue 1332)

## In plain words

Background: the paid relay suite starts real model sessions and checks that a worker's question reaches the coordinator's mailbox. Issue 1332 asked for one run at the default limits showing C1, C2, C4, C5 and C6 all passing.

What each answer does: the target is not met. C2 passed. C1 failed. C4 was never run (the budget rule refused it before it started). C5 and C6 were skipped because the suite stopped at C4. Nothing was fixed and nothing was rerun, as the plan requires; the pull request therefore says Refs, not Fixes.

Risks: the cost figures are estimates from a deliberately high price table, so the run may have cost less than the 24.66 USD shown; a green free-test run (164 passed, 8 skipped) is not live proof of any case.

## Starting state (Task 1 and the first lines of the log)

- `./artifacts/t1-run-inputs.md` first line `ready`; HEAD and `origin/integration` both f7c1963696a890f0533447002aa50a54882effb0, rev-list count 0, no difference in `src/` or `tests/`.
- `./artifacts/t2-paid-run.log` lines 1 to 8: same commits, count 0, empty differences, evidence folder with 0 entries, launchers `/home/coder/.local/bin/orca-ide` and `/usr/local/bin/claude`. Run started 2026-12-22T19:17:52Z and took 2639.99 s.
- The coordinator ran the command once from `./artifacts/t2-run-command.md` (all seven inherited variables removed). The log has one pytest header and one `exit status` line (`exit status: 1`; summary `2 failed, 168 passed, 2 skipped`, which includes the free tests of `tests/paid` run in the same invocation).

## Cases

| Case | pytest outcome | Case file | Witnesses and reason |
|---|---|---|---|
| C0 (pilot) | passed | `.dev/eval-runs/issue-1332-paid-run/C0.json` | its own sender summary: scan complete, one ask relayed (`ask1:ed1ce0dc-1293-4ba9-aba3-6239f1549074:rec:f82b99e8-c6de-4092-bd31-4006fa1f1c8f#0`), nothing failed or skipped. Not a target case. |
| C1 | failed | `.dev/eval-runs/issue-1332-paid-run/C1.json` | `mailbox_seconds` null and `relay_message_ids` empty: no relay message with the expected id reached the coordinator mailbox within the limit and grace (log line 201: `no relay message for ask1:e247d21f-c16c-490b-ab46-46c6bdc16ef9:rec:d81e774a-600c-460b-95cc-45b1e93b4440#0`). The ledger witness was never reached. See the diagnosis below. |
| C2 | passed | `.dev/eval-runs/issue-1332-paid-run/C2.json` | `relay_message_ids` `["msg_c4b94e1aa066"]` (one), `mailbox_seconds` 303.547 and `delivery_seconds` 303.547 against `limit_seconds` 600 (`DELIVERY_LIMIT_S`); the delivered ledger row is asserted by the case itself (`tests/paid/test_terminal_asks_real.py` lines 167 to 171; 165 to 169 before the Task 3 docstring edit) and is not saved to a file: the pass in the log (line 189) means it held. A later relay pass was checked and the ask stayed pending (`first_time_gates.c2_pending`). |
| C3 | passed | `.dev/eval-runs/issue-1332-paid-run/C3.json` | no relay for a grey suggestion or a quote: three relay passes, each `relayed: []`, `rows: []`. Not a target case. |
| C4 | failed in the log, never run | `.dev/eval-runs/issue-1332-paid-run/C4.json` (costs only, no witness keys) | refused at admission by the budget rule before any C4 session started: `admission refused: 24.66 spent + 1.50 expected + 0.00 reserve is over 22.0 USD` (log line 215). No product behaviour was tested. This is not a product failure. |
| C5 | skipped | no file | skipped with `OPEN BLOCKER`: the suite stopped earlier at the C4 admission refusal (`tests/paid/test_terminal_asks_real.py` line 87; line 85 before the Task 3 docstring edit). |
| C6 | skipped | no file | same reason as C5. |

## Stop reason and spend

- Stop reason: the budget admission rule at C4 (`BudgetStop`), not a harness error and not the second-failed-case rule. C5 and C6 then skipped.
- Estimated cost 24.658 USD (basis `estimate` for every session, `C4.json` `total_usd`) against the hard stop of 25 USD and the admission limit of 22 USD. Calls: 29 (coordinator 12, c0-worker 2, c0-sender 2, c1-worker 3, c2-worker 1, c3-idle 1, c3-quote 8) against 600 and 540. The estimates come from a deliberately high price table (`docs/developer-guide/paid-tests.md`, "The caps"), so the real cost can only be lower.
- Models seen in the case files: `claude-sonnet-5-5` and `glm-5.3` (the worker models `haiku` and `sonnet` as the gateway maps them); no Opus model.

## Diagnosis of C1 (read-only, from the saved evidence)

Question: was the ask seen by the sweep, was it relayed, and where did it stop.

Evidence read: `screens/C1-c1-worker.txt` and `screens/C1-coordinator.txt`, the saved transcripts of the C1 worker (`transcripts/e247d21f-c16c-490b-ab46-46c6bdc16ef9.jsonl`) and of the coordinator (`transcripts/029b6a12-98b5-46d5-93b8-7923804202a3.jsonl`), `relay-messages.txt`, `C1.json`, the log, and the code at `src/superclaude/cli/sweep/asks.py` and `tests/paid/`. All times are UTC.

1. The worker session printed the marker line twice, in two assistant records of the same session: `d81e774a-600c-460b-95cc-45b1e93b4440` at 19:21:29.642 and `09549a97-42be-46f2-8504-9ea7ddd06a64` at 19:22:20.173. Between them, at 19:22:11.573, the worker's transcript holds a user record whose text is the launch command itself (`HOME=... claude --model haiku --session-id e247d21f-...`): the same launch command was typed into the already running session a second time (`screens/C1-c1-worker.txt` lines 17 to 21 show it).
2. The harness took the first marker. `marker_worker` (`tests/paid/test_terminal_asks_real.py` lines 187 to 193) polls the transcript and returns the first marker it finds, here `d81e774a`, and the case then waits for exactly that ask id (`delivered_within_limit`, line 326).
3. The ask was seen and relayed, under the second record's id. The coordinator's transcript holds an ask-relay message for `ask1:e247d21f-c16c-490b-ab46-46c6bdc16ef9:rec:09549a97-42be-46f2-8504-9ea7ddd06a64#0` at 19:24:06.884, 157 s after the first marker and 107 s after the second, both far inside the 600 s limit. The coordinator's screen shows it receiving ask-relay status messages (`screens/C1-coordinator.txt`).
4. Why the id is the second record's: `_marker_asks` in `src/superclaude/cli/sweep/asks.py` (lines 103 to 109) looks at every assistant record that has text, not only the last one, and skips a record when any later user record is a person's own words (`_is_human_reply`, lines 83 to 92: not a tool result, not injected, not a bare nudge). The re-typed launch command at 19:22:11.573 is such a record, so the first marker (`d81e774a`) was settled and skipped; the second (`09549a97`) has no later person's record and stays open. `_first_copies` (lines 172 to 187) then has one copy to keep. The module docstring of that file (lines 6 to 7, "the last assistant record that has text") describes the rule more narrowly than the code does, and an earlier version of this record repeated that wording; the code is what applies. The assistant record at 19:22:20.007 between the two holds only a thinking block and no text, so it carries no marker. I did not run the sweep on the transcript, so this is the reading of the code against the saved records, not a replay.
5. Where it stopped: at the harness's id match. The product path (seen, minted, relayed to the mailbox) worked for this session; the case failed because its expected id was the id of the earlier record. Nothing after the delivery assertion (one ledger row, the bare `continue`, the real answer) was reached.

What the evidence cannot tell: why the launch command was sent twice. The only code that sends it again is the launch retry loop (`tests/paid/harness.py` lines 457 to 469), which resends when the screen after 6 s matches the launcher's exec failure; the per-attempt screens were not saved and the saved C1 screens show Claude Code started normally (only the harmless `ccsession-orca not found` warning). It also cannot tell the ledger row's state: the ledger file lived in the pytest temporary folder, which no longer exists, and no sweep report was saved for C1. The failure happened before the gateway restart of 19:42 to 19:43Z (C1 ended near 19:35), so that restart is not its cause.

Recorded as it is: C1 failed as the suite defines it. The plan forbids changing the harness or its pass rule, so nothing was changed.

## Free tests (Task 4)

`./artifacts/t4-free-tests.log`: `164 passed, 8 skipped, 1 warning in 1.77s`, `exit status: 0`. The 8 skips are the paid-gate canary and the seven real cases (C0 to C6), counted as skipped. This run is not live proof of C1, C2, C4, C5 or C6; it only shows that the free regression tests of `tests/paid` pass.

## Caveats

- C5 tests the retired automation path (`test_c5_real_automation_with_coordinator_busy`), not the production engine's asks module in `src/superclaude/cli/asks/module.py`; it was skipped in this run anyway.
- A pass of the mailbox witnesses (as in C2) shows arrival in the coordinator's mailbox only; it does not show that a person saw the question.

## Docstring (Task 3)

`./artifacts/t3-docstring.md`: one sentence was added to the module docstring of `tests/paid/test_terminal_asks_real.py` (new lines 9 and 10) after the paid run, saying that a pass is evidence of delivery by the relay path and not of the model's own behaviour. Lines 3 to 8 are unchanged and say delivery to the coordinator's mailbox, "not that a person saw it". The pass rule is unchanged.

## Verdict

C1, C2, C4, C5 and C6 did not all pass: C2 passed; C1 failed (no relay message with the expected ask id reached the mailbox; the session printed the marker twice and the relay carried the second record's id); C4 was not run (admission refused at 24.66 USD against the 22 USD limit, recorded as failed by pytest, never exercised, not a product failure); C5 and C6 skipped; free tests 164 passed, 8 skipped, exit 0; the pull request says Refs.
