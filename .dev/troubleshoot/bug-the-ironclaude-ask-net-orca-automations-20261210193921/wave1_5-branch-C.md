# Wave 1.5 Branch C (semantic restrictions), returned by troubleshoot-analyst, persisted on receipt

degraded: true (Augment hit only .dev planning notes; Grep + Read)

Worker summary: (1) the exit rule is fixed by contract (WORKER-CONTRACT.md:157; relay.py:5, :206, :216; tests/asks/test_asks.py:241-263), so a fix can only change when coverage counts as unknown (probes.py:947, report.py:899-919). (2) Comments say a cut tail is unknown when it "holds no assistant record" (models.py:242, report.py:24, report.py:902) but the code checks "no human reply" (probes.py:947), and tests/sweep/test_asks.py:436-455 pin the code's version. (3) Limits: WORKER-CONTRACT.md:145 covers every open worker terminal including person-started sessions; no rule forbids excluding the relay job's own sessions; the 256 KiB tail is pinned by tests/sweep/test_probes_allowlist.py:1983 and :2099 but marked proposed (probes.py:114; docs/designs/orchestrator-mode.md:1016); a head+tail read pattern exists (orchestrator-mode.md:62); costly transcript reads are limited to triggered workers (WORKER-CONTRACT.md:139).

Rows (verbatim, abbreviated list of the 41 returned):

- src/superclaude/core/WORKER-CONTRACT.md:157 (precheck) — "**The precheck never reads a failure as nothing to relay.** `superclaude asks relay --check` exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing."
- src/superclaude/core/WORKER-CONTRACT.md:145 (S14 scope) — "It applies to every open worker terminal, with or without a Dispatch, including a session a person started."
- src/superclaude/core/WORKER-CONTRACT.md:150 (answered) — "A marker ask stops being pending only when a later human user record (not a `tool_result`, not an injected system record) appears; ..."
- src/superclaude/core/WORKER-CONTRACT.md:139 (cost) — "Costly probes (transcript tail, screen read) run only for workers a trigger fired for in this sweep. ..."
- src/superclaude/core/WORKER-CONTRACT.md:158 (lapse) — "Every coordinator start and wake runs `superclaude asks net-status`; when it reports the job missing, disabled or the last scan older than 10 minutes, the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`."
- src/superclaude/cli/sweep/probes.py:114 — "TRANSCRIPT_TAIL = 256 * 1024  # proposed (DESIGN 17 open item 19)"
- src/superclaude/cli/sweep/probes.py:947 — "ask_coverage_unknown=readable and not complete and not saw_reply,"
- src/superclaude/cli/sweep/models.py:242 — "# True when the tail is cut and holds no assistant record, so an ask could be outside it:"
- src/superclaude/cli/sweep/report.py:916 — "\"complete\": not unknown and not unscanned,"
- docs/designs/orchestrator-mode.md:1016 — open item 19: byte limits proposed, rationale before release.
- docs/designs/orchestrator-mode.md:62 — head 512 KiB + tail 512 KiB read for ledgers over 1 MiB.
- tests/sweep/test_probes_allowlist.py:1983 — "assert probes.TRANSCRIPT_TAIL == 256 * KIB"
- tests/sweep/test_asks.py:449 — "assert tail.tail_complete is False and tail.ask_coverage_unknown is True"
- tests/sweep/test_asks.py:455 — "assert tail.tail_complete is False and tail.ask_coverage_unknown is False"
- tests/asks/test_asks.py:241 — "def test_check_exits_1_only_for_a_complete_scan_with_nothing_to_relay(tmp_path, files):"
- tests/asks/test_asks.py:253 — "def test_check_fails_open_on_a_failed_scan_unknown_coverage_or_an_error("

Worker note: coverage is computed host-wide before the own-project filter (relay.py:189 before :192). Parent: O15/N5 show the remaining rows are this project's; the sweep is project-scoped (scope.py, probes.py:1987).
