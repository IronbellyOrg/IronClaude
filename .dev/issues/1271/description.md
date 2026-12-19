# Description given to /sc:issue --create

Add a free (no paid run) lifecycle-matrix test that runs every shipped recurring job's real command line as a fresh process over the binding states it can meet, starting with the ask-relay automation.

Why: issue 1263 shipped with a green test suite. Every payload in tests/asks/test_asks.py has exactly one Run (`payload_of` hard-codes `"runs": [RUN]`, line 53); the only two-Run test (lines 334-344) asserts the failure string "no single Run to send to" as the expected result; no test runs the CLI wiring (`commands.py:38-62`) or reads `net.PROMPT`. The paid suite always passes `--run` and rewrites the real automation's precheck and prompt to add it (tests/paid/harness.py:526-562), so it exercised a different command than production runs. A scratch replay (fake `orca`, real `superclaude asks relay --send`) gave: 1 in-scope ledger Run sends; 2 Runs exit 1 "no single Run to send to"; 0 Runs exit 1 with the same text; identical at commit 49014b66e and at origin/integration. The producer's multi-Run output was already pinned a week earlier in tests/sweep/test_ledger_input.py:110-117, and nothing connected the two.

Proposed change (a proposal, not an approved plan):
- A new test module (for example tests/lifecycle/test_launch_paths.py) and a short docs/developer-guide/lifecycle-matrix.md with rows: fresh session, restart, unbound, one Run, several Runs, several projects, installed copy older than source.
- The test reads the argv from `net.create_args` and the command in `net.PRECHECK` / `net.PROMPT` unchanged, runs it as a fresh process in a temp HOME with a fake `orca` on PATH (run-current prints "No Run is bound to this terminal."; run-list and the ledger give 0, 1 or 2 Runs), and passes per row only when the ask is delivered or the output names the missing Run and the remedy.
- Reuse the captured no-binding fixture (tests/sweep/test_probes_allowlist.py:905) and the sweep test environment's fake orca so the fake follows the producer's real output.
- Consumer tests (test_asks.py) should build their payloads from the producer's output shapes, one case per shape the producer's tests pin.

Replay test (must FAIL on today's code): the two-Run and zero-Run rows exit 1 with "no single Run to send to" at commit 49014b66e and at origin/integration. These rows are expected to fail until issue 1263 is fixed; they gate that fix.

Evidence: `.dev/brainstorms/20261210-1263-process-rca/root-cause-report.md` (section 6, rank 2) and `lenses/05-tests-and-acceptance.md` (replay table and pseudo-test), `lenses/07-deploy-restart-automation.md`, in the coordinator checkout (not committed).

Risks: the fake orca can drift from real Orca (mitigated by recorded real output as fixtures); about 150 lines. Out of scope: fixing issue 1263, the paid-suite parity rule, reviewer rules and release gates.
