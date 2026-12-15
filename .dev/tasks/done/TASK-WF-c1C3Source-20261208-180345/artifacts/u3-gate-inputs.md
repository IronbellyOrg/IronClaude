# U3 gate inputs (issue 1142, second follow-up): observation only

The gate decision belongs to the coordinator. All paths are relative to the package `artifacts/` folder.

In the first paid run (Task 6) C4 did not run: budget admission refused it before it started (./t6-paid-run.log:53, "admission refused: 21.31 spent + 1.50 expected + 0.00 reserve is over 22.0 USD"). C4 then ran in the separate, user-directed second run (./rerun-report-c4-c6.md) and failed before it reached its gates:

- **Title capture at ask:** the C4 worker's `terminal.title` was `paid-test:run_f26584d6197f:c4-worker`, so the `paid-test:` prefix survived at ask (./evidence-c4-c6/titles/at-ask-worker-show-ctx_7bed0ad9da64.json). No capture at the end exists, because the case failed first.
- **Sweep captures:** both (`default` and `run`) were taken while the worker waited and show 0 asks (./evidence-c4-c6/sweeps/default/result.json and sweeps/run/result.json). The cause is that the worker backgrounded its ask command (see ./rerun-report-c4-c6.md section 0). The `run` capture read the C4 worker as one `working` row, `orca:ctx_7bed0ad9da64`.
- **Push message type and ledger `receipt` against the transport `msg_` id:** the harness evidence holds neither (no ledger row was created). The coordinator transcript shows the push as type `question`, transport id `msg_883b09b89cb0`, received 2026-12-08T19:46:37Z (./evidence-c4-c6/transcripts/c074a400-8bfa-4c1b-9960-865456a643ea.jsonl).
- The coordinator opened no question menu in C0 to C5 (every tool call was Bash: ./evidence/C0.json to C3.json and ./evidence-c4-c6/C4.json and C5.json, `coordinator_tools`).
