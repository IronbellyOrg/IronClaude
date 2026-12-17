# Tier 1 reflection card (Wave 1C)

Producer: root-cause-analyst agent (read-only instruction; it reports using Read and Grep only, no codegraph). Persisted unchanged by the orchestrator, 2026-12-10T20:40Z.

```yaml
card: t1
coverage_assessment: >-
  Every item in the spec's Files and Acceptance lists, and every point of the design's Amendment, maps to a task. The mapping is RELAY_SEND and is_relay_job plus the byte-identical PROMPT to Task 2; the tail exclusion to Task 3; `and not stale` for unjoined rows only, with Orca-joined rows kept strict, to Task 4; excluded_rows and the wording fix to Task 5; `coverage_excluded`, the keyword `excluded` with a default, and matching by session to Task 6; the defensive read to Task 7; and the contract line, gated on the owner's go, to Task 8.
  I checked the code against the plan and found the main logic correct. Ledger row_ids and the sweep's excluded_rows ids are both `sanitize(r.row.row_id)` (report.py:908, :1005), so they match. check() can reach 1, because payload_of sets scope.runs=[RUN] and pending_relays filters on (None, run_id) (relay.py:211-214, store.py:150-160). The plan's PROMPT literal equals net.py:22-25 byte for byte. Nothing outside store.py enumerates resolution values; the only uses are store.py and tests that assert reply_observed (tests/asks/test_asks.py:185, tests/paid/test_terminal_asks_real.py:351, :671). No sweep module imports cli.asks, so importing RELAY_SEND into net.py makes no import cycle.
  Three spec items have no explicit check in any task: "limited to the files listed", "no new type errors" (only ruff runs) and the design's "check every resolution consumer" step. The stale rule can exclude a session that is still open; the Amendment accepts this, and Task 4's comment and Task 8 name it.
  The gaps are in the test instructions, not the logic. Two would make tests fail if followed as written.
findings:
  - id: T1-F1
    grade: Medium
    task: Task 3
    claim: >-
      Task 3 says to build the cut-tail tests with the `_tail` helper "with padding so the tail is cut". That helper writes the records first and appends the padding after them. A pad big enough to cut the file therefore pushes the relay Bash tool_use out of the last 256 KiB. is_relay_job then sees no command, and the "exact RELAY_SEND gives unknown False / excluded True" test fails even when the code is right. The other two cases in that test would pass without testing anything.
    evidence: tests/sweep/test_asks.py:70-85 (the helper appends filler after the records); tests/sweep/test_asks.py:436-448 (the existing cut test puts large records before the final ones instead); probes.py:972-980 (only the last TRANSCRIPT_TAIL bytes are kept)
    recommendation: >-
      In Task 3, tell the implementer to put the relay Bash tool_use record after the padding. Either add a `pad_before` option to `_tail` or write the file the way test_a_cut_tail_is_known_only_when_a_person_replied_in_it does (large records first). Also assert `tail.tail_complete is False`, and assert that `is_relay_job` is True on the records that were actually read.
  - id: T1-F2
    grade: Medium
    task: Task 5
    claim: >-
      Three existing tests compare the whole `ask_coverage` dict with `==` against a dict of three keys. Adding `excluded_rows` breaks all three. Task 5 names only test_cli_contract.py:1051-1055 as needing an update, and its other acceptance criteria imply the existing report tests pass unchanged.
    evidence: tests/sweep/test_report.py:768-774, :777-787, :790-801 (exact dict equality); report.py:915-919 (today's three keys)
    recommendation: >-
      Add to Task 5: update the expected dicts in test_report.py:770, :783 and :797 to include `"excluded_rows": []`. Verify with `uv run pytest tests/sweep/test_report.py -q`. tests/observe/test_sweepfile.py:151-159 only stores a coverage dict and does not read it strictly, so it needs no change.
  - id: T1-F3
    grade: Note
    task: Task 4
    claim: >-
      The `tail()` builder and `_tail_result` in test_classify.py accept no `ask_coverage_unknown` or `ask_coverage_excluded` argument. `_tail_result` also always adds a tab-map entry and joins its tail to an Orca row. So the planned tests, including stale unjoined rows "with or without a tab-map entry", cannot be built with these helpers as they are.
    evidence: tests/sweep/test_classify.py:176-197 (tail builder parameters), :1672-1680 (_tail_result fixes tab_map=(entry("S"),)), :135-144 (make_ctx with a 6 h window)
    recommendation: >-
      In Task 4, say to extend `tail()` with `**kw` passed to TranscriptTail, or to use `dataclasses.replace`, and to build unjoined rows with `sweep_input(..., orca_rows=(), tab_map=())` and `tab_map=(entry(sid),)`, not with `_tail_result`.
  - id: T1-F4
    grade: Note
    task: Task 6
    claim: >-
      The list of existing positional `observe` callers has stale line numbers and misses one caller. The real lines are test_asks.py:163, 164, 175, 176, 181, 192, 193, 204, 225, 495, 613, 617, 623 and 632, plus paid tests :692 and :711. The plan cites :161-229, :493, :610, :629 and paid :649.
    evidence: Grep `observe\(` over the repo (tests/asks/test_asks.py:163-632; tests/paid/test_terminal_asks_real.py:692, :711); store.py:85-91
    recommendation: >-
      Correct the citations in Task 6. The behaviour is not affected, because the new parameter is a keyword with a default.
  - id: T1-F5
    grade: Note
    task: Task 6
    claim: >-
      The plan's match by session compares `ask1:<sid>` with `transcript:<sid>`, but the two sides take the sid from different places. In the ask id it is `path.stem` (probes.py:933). In the row id it is the sessionId of the tail's last complete record (probes.py:927-928, classify.py:1076). When these differ (a transcript file that holds another session's records), the session match misses. An ask stored under `orca:<dispatch>` would then close as reply_observed, the very case Amendment point 3 is meant to prevent.
    evidence: probes.py:924-933; classify.py:1076, :1086; sweep/asks.py:140, :198, :317 (ask ids embed the passed session_id); store.py:112-134
    recommendation: >-
      In Task 6, add a test or a one-line comment stating the assumption stem == sessionId. Optionally also match on the row's own transcript stem. At minimum, list it as a known limit in the plan.
  - id: T1-F6
    grade: Note
    task: Task 5
    claim: >-
      The module docstring of report.py repeats the wrong "no assistant record" wording and the plan does not fix it. Task 5 fixes only :411-413 and the `_ask_coverage` docstring. The new `excluded_rows` key is also missing from the JSON key docs at that spot.
    evidence: report.py:23-26, :412, :902; models.py:242-243
    recommendation: >-
      Extend Task 5 to rewrite report.py:23-26 so it says "no human reply" and documents `excluded_rows`. Check with Grep that "no assistant record" no longer appears under src/superclaude/cli/sweep.
  - id: T1-F7
    grade: Note
    task: plan-wide
    claim: >-
      Three spec acceptance items have no check in any task: "change limited to the files listed under Files", "no new type errors" (Task 7 runs ruff but no type checker), and the design's "check every consumer that enumerates resolutions". I ran the resolution check myself and found no consumer outside store.py.
    evidence: source.md:37-38; merged-output.md:26, :41; Grep `reply_observed|closed_unanswered` outside .dev (store.py:13-14, :94, :143 and tests only)
    recommendation: >-
      Add a closing step, or a criterion under Task 7: `git diff --name-only` lists only the spec's files and tests; the project's type check runs on the changed modules if one is configured; record the result of the resolution-consumer search.
risks:
  - Task 8 comes last and is gated on the owner's go. If the go is refused, Tasks 3-7 still ship stale exclusion and coverage_excluded closing, which go beyond WORKER-CONTRACT.md:145 (every open terminal) and :150 with no contract wording to cover them.
  - The stale rule can exclude an open, idle, unjoined terminal (last record older than the 6 h window). An unanswered question buried more than 256 KiB before its end then closes as coverage_excluded. This narrow risk was accepted in the Amendment.
  - is_relay_job excludes any session whose tail holds the exact `superclaude asks relay --send` Bash call, including a coordinator or worker that ran it by hand. Its older, cut-off asks are no longer covered.
  - The check() tests for exit 1 would already pass on today's code. They only test the fix through the coverage_excluded resolution assertion; the end-to-end path from sweep JSON to exit 1 rests on the Task 5 test that complete stays True when only excluded rows exist.
  - The fix was not shown to make the live job exit 1. Live sessions with no recent human reply still keep the gate open, by design.
self_confidence: 0.80
```

Producer's own note: it used only Read and Grep; it did not check how `_join_transcripts` treats a tab-map entry with no Orca row, nor whether a type checker is configured.
