# Issue 1332: result of the third paid run

## In plain words

Background: the paid relay suite starts real model sessions and checks that a worker's question reaches the coordinator's mailbox. The third run, on 2026-12-23, passed: 177 tests passed, none failed or skipped, exit status 0.
What each answer does: No answer needed.
Risks: one run only; the pass proves delivery to a mailbox, not that a person saw the question; the run used raised spending limits, so the issue's words "at the repo default caps" are not met.

## Run

- Log: `.dev/eval-runs/issue-1332-paid-run-3.log` ends `177 passed, 1 warning in 2953.78s (0:49:13)` and `exit status: 0`.
- Started 2026-12-23 about 18:33 UTC on `ac7e461bf`, the integration head (commit as reported by the coordinator; the evidence files do not record it).
- Limits, as set by the run command: 600 USD and 14,400 model calls (admission 570 USD, 13,680). The evidence files do not record them.
- Estimated spend 46.30 USD (a deliberately high price table) and 59 model calls, summed from the 12 transcripts.
- Model ids in the transcripts: `claude-sonnet-5-6`, `claude-haiku-5-5`, and `claude-gw-tier1b` (2 records, wake-up session). No GLM or Opus id.
- Short checks by the coordinator before the run: without the background switch the typed line was queued and the wait was moved to the background; with it, queued and not moved; the Haiku turn printed `PASS`.

## Cases

The case files are in `.dev/eval-runs/issue-1332-paid-run-3/`. Ledger rows are not saved there: where a row is named, the pass means the test's assertion on it held.

| Case | What proves it | What the pass does not prove |
|---|---|---|
| C0 pilot | `C0.json`: the sender's own summary lists the ask as relayed; send took 10.0 s; model and cost resolved | mailbox arrival (not checked in C0) |
| C1 worker question | `C1.json`: one message `msg_e05bc60731f0` after 202 s (limit 600); one delivered ledger row; a bare `continue` left it open; a real answer closed it; body in `relay-messages.txt` | nothing beyond the suite-wide limits below |
| C2 question menu | `C2.json`: one message `msg_b54d052e16fa` after 127 s; Red, Green, Blue in order; still open after a second pass | the 94-minute wait (held by a free test only) |
| C3 no false relay | `C3.json`: three complete passes, nothing relayed, no ledger row | other wordings of typed text or quoted markers |
| C4 dispatched worker | `C4.json`: question reached the coordinator in 1.1 s; one message `msg_7e5902f8d75f` after 40 s; one ledger row; no second message in 102 s | a lost push (not exercised); a second message after that window |
| C5 automation, busy coordinator | `C5.json`: busy verdict true (sent 19:11:16, inside the 19:10:18 to 19:13:49 wait; read 19:13:51); message `msg_227ac6c70a7c` after 211 s; Orca run 1 completed; automation removed | a later relay pass (not exercised); today's Sweep Engine path: C5 runs the retired automation |
| C6 two questions | `C6.json`: messages `msg_f81f52239d5e` (210 s) and `msg_aaedffed7d8f` (154 s) with distinct ids; the answer closed only its own | the crash and two-passes-at-once parts run on local files with a fake send, not on live sessions |

The "unparsed check results" of 1 or 2 in `C4.json` to `C6.json` are plain `No messages.` replies.

## Not proven by any case

- That a person saw a question, or how a model behaves on its own.
- A coordinator without `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`: the suite's coordinator ran with that switch.
- Repeatability: this is one run.
- Which model answered Claude Code's background calls: transcripts do not record it. For the Orca wake-up session the settings are also not recorded, so its background calls may have reached the shared pool.

## Acceptance criteria of issue 1332

| Part of "Done when" | State | Met by |
|---|---|---|
| One paid rerun of the relay suite | met | this run |
| At the repo default caps | **not met as written** | limits raised on the owner's word of 2026-12-23: "paid runs are always authorized. Update your memory to know that cost is never a concern or a reason to hold up anything and ask for user confirmation". The default-cap run (pull request 1648) stopped at C4 on the budget rule |
| On current integration | met | `ac7e461bf` |
| C1, C2, C4, C5, C6 pass | met | the case files above |
| Suite docstring says it proves delivery, not the model's behaviour | met | `tests/paid/test_terminal_asks_real.py`, lines 9 and 10 (pull request 1648) |
| Results file and `uv run pytest tests/paid -q` passing | met | this file; 169 passed, 8 skipped on `ac7e461bf` |

The pick-up note also asks not to change the pass rule. `test_terminal_asks_real.py` differs from the first run's commit (`f7c1963696`) only by that docstring sentence. How sessions are started and how results are read did change (pull requests 1682, 1690, 1714).

## Related

- Pull request 1648: first run record and docstring.
- Pull request 1682: the test code no longer types the launch command twice.
- Pull request 1690: a sent question is no longer counted as answered (product fix), and test-code reading fixes.
- Pull request 1714: `haiku` kept off the shared model pool.
- Issue 1700: three cases where a question shows twice or stays open (open, not part of this issue).

## Raw files (not in git)

They stay in `.dev/eval-runs/` of the issue-1332 worktree (ignored by git). sha256, paths relative to `.dev/eval-runs/`:

```text
a431dff4e9995d4f00443b683bf929b15a967f7b97b29943d3f6f653525f465c  issue-1332-paid-run-3.log
c6ad4d1ad2ae46f8e0472c16f8583450e5488557a363abc603cac6ca3c44c091  issue-1332-paid-run-3/C0.json
088706d4076c3584314ce481f8119981424ced66760689ad0141a77a41089f13  issue-1332-paid-run-3/C1.json
91cbea17a19fd9a4dbd7dbf006c9e396190c23f2011240fcdec4e1aff0ef46e1  issue-1332-paid-run-3/C2.json
01c2169006c3c225cfb42f1757b91ec16edd78b4c083587101083bef0826c375  issue-1332-paid-run-3/C3.json
5786b415cf18454073a296d5a7d50bca8c721b7e59d71605ab0b693c32fb125b  issue-1332-paid-run-3/C4.json
f66c78a3136d2fcb02fff4a1d316e0c6d36f6a83209785e2fdbbaabc55295dfd  issue-1332-paid-run-3/C5.json
b5d7690d98b631b78d9564b30c3982b1bd72eef9fdda7888137280243efa2eb3  issue-1332-paid-run-3/C6.json
a718891806e65e3371e2d6f4b1b484b9c9c010969dbe1d57430f203672d40269  issue-1332-paid-run-3/overlay-hashes.json
24867c64db941cea0430ed6e0977984929ba38153169f87b1b22dd5c54ddbd00  issue-1332-paid-run-3/relay-messages.txt
979e20d2d4e21559f429ec308fa18ead56b155ba6a71d9c98528956c759020b3  issue-1332-paid-run-3/screens/C0-c0-sender.txt
dd7c0bc238c7418671496bbb7b02874b228763ae1ce81accf482c2196f0e3f72  issue-1332-paid-run-3/screens/C0-c0-worker.txt
f599425754bff94e6c7a68fa8f8b803c5354cc0d8159f86d09cf267e19292d0c  issue-1332-paid-run-3/screens/C0-coordinator.txt
979e20d2d4e21559f429ec308fa18ead56b155ba6a71d9c98528956c759020b3  issue-1332-paid-run-3/screens/C1-c0-sender.txt
dd7c0bc238c7418671496bbb7b02874b228763ae1ce81accf482c2196f0e3f72  issue-1332-paid-run-3/screens/C1-c0-worker.txt
54f0b7097bb1a7cfa09e580a9917a4b85abc0928e9d0c8a087b96452dae8cdbf  issue-1332-paid-run-3/screens/C1-c1-worker.txt
7d6bb6b88c5de469a4033f0e48272c24aa8db36e272834250922626bddf3678f  issue-1332-paid-run-3/screens/C1-coordinator.txt
979e20d2d4e21559f429ec308fa18ead56b155ba6a71d9c98528956c759020b3  issue-1332-paid-run-3/screens/C2-c0-sender.txt
dd7c0bc238c7418671496bbb7b02874b228763ae1ce81accf482c2196f0e3f72  issue-1332-paid-run-3/screens/C2-c0-worker.txt
54f0b7097bb1a7cfa09e580a9917a4b85abc0928e9d0c8a087b96452dae8cdbf  issue-1332-paid-run-3/screens/C2-c1-worker.txt
f549b71a913721b938ad1d169ba2e798e42ff8927b43dcec6f3f437ea7753c1d  issue-1332-paid-run-3/screens/C2-c2-worker.txt
68132153bd5a2c6d789224cb88e59acf3cc94b138d61e5f2ec0c573abb69c108  issue-1332-paid-run-3/screens/C2-coordinator.txt
979e20d2d4e21559f429ec308fa18ead56b155ba6a71d9c98528956c759020b3  issue-1332-paid-run-3/screens/C3-c0-sender.txt
dd7c0bc238c7418671496bbb7b02874b228763ae1ce81accf482c2196f0e3f72  issue-1332-paid-run-3/screens/C3-c0-worker.txt
54f0b7097bb1a7cfa09e580a9917a4b85abc0928e9d0c8a087b96452dae8cdbf  issue-1332-paid-run-3/screens/C3-c1-worker.txt
f549b71a913721b938ad1d169ba2e798e42ff8927b43dcec6f3f437ea7753c1d  issue-1332-paid-run-3/screens/C3-c2-worker.txt
352e17abecc92c638140827cd3cf287d02c6c1d011f4cafaf0bcbeac8b581a72  issue-1332-paid-run-3/screens/C3-c3-idle.txt
9d028516493a6f8596f7b3d3525dd3e591d8588ecc53110a5a7ae9ddcd574ca7  issue-1332-paid-run-3/screens/C3-c3-quote.txt
b1362587c0178e32945b06c5b32834bd63510337bce0f84f33235c1d594d19bb  issue-1332-paid-run-3/screens/C3-coordinator.txt
979e20d2d4e21559f429ec308fa18ead56b155ba6a71d9c98528956c759020b3  issue-1332-paid-run-3/screens/C4-c0-sender.txt
dd7c0bc238c7418671496bbb7b02874b228763ae1ce81accf482c2196f0e3f72  issue-1332-paid-run-3/screens/C4-c0-worker.txt
54f0b7097bb1a7cfa09e580a9917a4b85abc0928e9d0c8a087b96452dae8cdbf  issue-1332-paid-run-3/screens/C4-c1-worker.txt
f549b71a913721b938ad1d169ba2e798e42ff8927b43dcec6f3f437ea7753c1d  issue-1332-paid-run-3/screens/C4-c2-worker.txt
352e17abecc92c638140827cd3cf287d02c6c1d011f4cafaf0bcbeac8b581a72  issue-1332-paid-run-3/screens/C4-c3-idle.txt
9d028516493a6f8596f7b3d3525dd3e591d8588ecc53110a5a7ae9ddcd574ca7  issue-1332-paid-run-3/screens/C4-c3-quote.txt
fb58fffa9914e477f751ca2a09431721dbec1cc116a9bdc227354c97e3e135d6  issue-1332-paid-run-3/screens/C4-c4-worker.txt
3a11cc26d60fd05b7615927f1bd89427a889fa07b6c96ec5b183654580325dbf  issue-1332-paid-run-3/screens/C4-coordinator.txt
979e20d2d4e21559f429ec308fa18ead56b155ba6a71d9c98528956c759020b3  issue-1332-paid-run-3/screens/C5-c0-sender.txt
dd7c0bc238c7418671496bbb7b02874b228763ae1ce81accf482c2196f0e3f72  issue-1332-paid-run-3/screens/C5-c0-worker.txt
54f0b7097bb1a7cfa09e580a9917a4b85abc0928e9d0c8a087b96452dae8cdbf  issue-1332-paid-run-3/screens/C5-c1-worker.txt
f549b71a913721b938ad1d169ba2e798e42ff8927b43dcec6f3f437ea7753c1d  issue-1332-paid-run-3/screens/C5-c2-worker.txt
352e17abecc92c638140827cd3cf287d02c6c1d011f4cafaf0bcbeac8b581a72  issue-1332-paid-run-3/screens/C5-c3-idle.txt
9d028516493a6f8596f7b3d3525dd3e591d8588ecc53110a5a7ae9ddcd574ca7  issue-1332-paid-run-3/screens/C5-c3-quote.txt
fb58fffa9914e477f751ca2a09431721dbec1cc116a9bdc227354c97e3e135d6  issue-1332-paid-run-3/screens/C5-c4-worker.txt
7243d1248102d382442cf69f9cf28eaf2f7bba319fd651b034b6bc9996920fc1  issue-1332-paid-run-3/screens/C5-c5-worker.txt
a1eff214f683d0abbc2197bbcb46361a19bcdf77ab634f7b6252521fb10d90c8  issue-1332-paid-run-3/screens/C5-coordinator.txt
979e20d2d4e21559f429ec308fa18ead56b155ba6a71d9c98528956c759020b3  issue-1332-paid-run-3/screens/C6-c0-sender.txt
dd7c0bc238c7418671496bbb7b02874b228763ae1ce81accf482c2196f0e3f72  issue-1332-paid-run-3/screens/C6-c0-worker.txt
54f0b7097bb1a7cfa09e580a9917a4b85abc0928e9d0c8a087b96452dae8cdbf  issue-1332-paid-run-3/screens/C6-c1-worker.txt
f549b71a913721b938ad1d169ba2e798e42ff8927b43dcec6f3f437ea7753c1d  issue-1332-paid-run-3/screens/C6-c2-worker.txt
352e17abecc92c638140827cd3cf287d02c6c1d011f4cafaf0bcbeac8b581a72  issue-1332-paid-run-3/screens/C6-c3-idle.txt
9d028516493a6f8596f7b3d3525dd3e591d8588ecc53110a5a7ae9ddcd574ca7  issue-1332-paid-run-3/screens/C6-c3-quote.txt
fb58fffa9914e477f751ca2a09431721dbec1cc116a9bdc227354c97e3e135d6  issue-1332-paid-run-3/screens/C6-c4-worker.txt
7243d1248102d382442cf69f9cf28eaf2f7bba319fd651b034b6bc9996920fc1  issue-1332-paid-run-3/screens/C6-c5-worker.txt
3f2ca6510246c57bf19101590c3d843c318178d3d61873d06cbed706f2441915  issue-1332-paid-run-3/screens/C6-c6-marker.txt
2b557fd186919582434f073bd86878b14c9052f00ef85e0c08b2d8c2c330f511  issue-1332-paid-run-3/screens/C6-c6-selection.txt
5d346061990ff45d2465eb413ca48da14f99a0994b3ef4aa2ea0316175f5b649  issue-1332-paid-run-3/screens/C6-coordinator.txt
57c1cdfae9a794ea89b291e820fd4ac07c33fbf5aba001fe621a8509c0be52ee  issue-1332-paid-run-3/sweeps/default/result.json
4505ef2e359bee16fa843a89b78ddb626e3046613b5f48549d3a9a70b8d2ad2f  issue-1332-paid-run-3/sweeps/run/result.json
64281fe17c747934d82899948ccb7a22226119b5eec120bc3c3aac1294404d6c  issue-1332-paid-run-3/titles/at-ask-worker-list.json
2760a424262d09b41111ec0bedecb589691c6ceb479904e5010b2e8c528c18fd  issue-1332-paid-run-3/titles/at-ask-worker-show-ctx_17c346eb4700.json
779b48ec074682fa72da5d0690ddafeded0b3e77ad34a19ae0ce5aa93b5c0c09  issue-1332-paid-run-3/titles/at-end-worker-list.json
e3b2abd552838802d12ac9957511181a04a708f976ca505a32e7373b339b6311  issue-1332-paid-run-3/titles/at-end-worker-show-ctx_17c346eb4700.json
17f58c3dd5dd03b3338afa7ece2f1ff857d09843e5395e08cdbe98d2e00b3fce  issue-1332-paid-run-3/transcripts/15365f48-8e4b-484a-bb3a-2a36b3cb1628.jsonl
fe3c8150ed843b661016f4e31df9140e120e85ea775c47b1fcae5f772b35b9b6  issue-1332-paid-run-3/transcripts/1603aedd-88e2-441a-bbbb-0f9c17e90d6c.jsonl
1742d17457e4a3cbc29224f9a7279c7517e520f59d99b720fccaee4656abdf25  issue-1332-paid-run-3/transcripts/1c0fd88e-57c9-48ca-b2b0-7c8b941d1e4e.jsonl
66752b4337e3128d06fad9ca564291c2342e6d29b86c57c85ae1bcdca2188158  issue-1332-paid-run-3/transcripts/35bc6014-a815-4edf-a537-71aa898174a2.jsonl
202af2897db64eebae29511d17cc206443034c4c5e91005f7acd238c5d4d3e20  issue-1332-paid-run-3/transcripts/473124d7-48c7-4864-86f6-7d5bbd7e1cd4.jsonl
49fbdf3cc25c17af8a3309f9585b20ba539981963a97cd5a48c5bd2f23d1bc31  issue-1332-paid-run-3/transcripts/52351917-9a0d-495f-a674-229a6192889f.jsonl
b51d0706567fa0beb86cf8a2208ec80a024af177c0cd6a2fcbf5960e765418a9  issue-1332-paid-run-3/transcripts/5a836b82-368f-4b90-a774-42bc672f2450.jsonl
1083fe0e279614d4f35169b38dc2342c7b1dba3d5a1c79b23ded4361ec15c9b2  issue-1332-paid-run-3/transcripts/7630cc2f-d717-4179-97c4-72fd56717e45.jsonl
d4a2c5566b1c6f293d90476b4aa0291dc3c35c7078b6229cb6e570f03ec46027  issue-1332-paid-run-3/transcripts/7ea0d732-6dc9-4cbc-bb28-f9969524bf2b.jsonl
7f90b95fe888257549dd29853f656a86d510427cd445b3a7292ac87ad97a16ef  issue-1332-paid-run-3/transcripts/9e00ffae-89af-42e1-a444-a49e58c321ef.jsonl
4a2bc383890100b18c6d11c5b5d0b9cec8cd98847e8e70e7b54f763fe2f3be16  issue-1332-paid-run-3/transcripts/e38a1c5b-c8c5-454d-9901-ce51b32b3921.jsonl
115c149938c59661c8272e639416a1f6efdb8e8dcc04ee7d75b03996c4220041  issue-1332-paid-run-3/transcripts/efa034b3-2de9-431a-91ee-4c1fbb37d99c.jsonl
```
