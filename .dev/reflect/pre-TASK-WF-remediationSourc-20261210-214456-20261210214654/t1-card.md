# Tier 1 card (Wave 1C, root-cause-analyst; persisted by the orchestrator, HTML entities of the transport decoded)

```yaml
card: t1
coverage_assessment: >-
  Every source.md acceptance bullet maps to a task with a checkable criterion: Task 1 (owner go, stop rule,
  :150/:157 sentences), Task 2 (model fields), Task 3 (stale/fresh/Orca classify tests and construction hints),
  Task 4 (excluded_rows, sanitize, three exact-dict tests, CLI contract shape, wording), Task 5 (coverage_excluded
  closing, orca:D1 matched through session, file-name assumption, re-seen to pending, resolution-consumer Grep),
  Task 6 (defensive read, check()==1 with run_id None or single Run, no-Run closing, closing check). The INF-*
  rows listed as unmapped in coverage.yaml are low-ratio inferred matches (parsed_count 0), not real gaps; a manual
  pass finds no spec item without a task. All line numbers checked match the integration copy in /tmp/integ-src.
  The material gap is correctness: under the join path in force (path B) the stale rule reaches Orca workers (T1-F1).
findings:
  - id: T1-F1
    grade: Blocking (Decision)
    task: Task 3
    claim: >-
      Under JOIN_PATH "B" (the production join path), a transcript whose tail is cut is never joined to its Orca row:
      it goes to joins.left with NOTE_TAIL_ONLY and is emitted as an unjoined transcript:<sid> row. Because
      ask_coverage_unknown requires a cut tail, every coverage-unknown row lands in the unjoined loop and the Orca row
      gets tail=None -> ask_coverage_unknown=False. So "Orca-joined rows stay strict (:1056-1059)" protects nothing
      in production: any Orca worker idle past the window with a cut, reply-less tail is excluded and its unseen ask
      closes as coverage_excluded. The plan's "stale Orca-joined row stays unknown" test can only be built in a shape
      production never produces (path A, or tail_complete=True with forced ask_coverage_unknown=True).
    evidence: >-
      /tmp/integ-src/src/superclaude/cli/sweep/classify.py:40-42 (JOIN_PATH = "B"), :758-777 (cut tail -> j.left,
      never joined), :812-831, :1040 & :1056-1059 (tail None -> False), :1068-1075;
      /tmp/integ-src/src/superclaude/cli/sweep/probes.py:949 (unknown requires not complete);
      /tmp/integ-src/tests/sweep/test_classify.py:1643-1650, :1672-1693 (incomplete tail leaves transcript:S unjoined)
    recommendation: >-
      Owner picks: (a) keep Orca workers strict - in classify.py unjoined loop exclude only when
      `stale and idx not in joins.left`, and add a path_b test in tests/sweep/test_classify.py where a stale cut tail
      tab-mapped to a Dispatch stays unknown/not excluded (first confirm from /tmp/recheck/out/sweep-stdout.json that
      13857fc3 and 300123bf are not in joins.left, else the gate stays open); or (b) accept the reach and drop the
      "Orca-joined rows stay strict" claim from Constraints and Task 3 and make the Task 1 contract sentence say
      Orca workers' sessions are covered too.
  - id: T1-F2
    grade: Medium
    task: Task 1
    claim: >-
      The acceptance runs tests/sweep/test_asks.py and tests/sweep/test_report.py claiming "both read the contract";
      neither reads WORKER-CONTRACT.md (only comments name it). The contract is pinned verbatim by
      tests/skills/test_worker_contract.py (and others), which the Task 6 closing check (tests/sweep, tests/asks)
      also never runs, so the wording edit is unchecked.
    evidence: >-
      /tmp/integ-src/tests/sweep/test_asks.py:1; /tmp/integ-src/tests/sweep/test_report.py:562;
      /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_worker_contract.py:19, :289-316
    recommendation: >-
      Task 1 acceptance -> `uv run pytest tests/skills/test_worker_contract.py
      tests/skills/test_coordinator_startup_contract.py tests/skills/test_confirmation_channels.py
      tests/issue_pipeline/test_brief.py -q`, and add them to the Task 6 closing check (no edits to them expected).
  - id: T1-F3
    grade: Note
    task: Task 6
    claim: >-
      "ask_coverage not a dict ... act like an empty set" can be misread as check() returning 1; coverage_unknown
      already returns True for non-dict ask_coverage, so check() returns 0.
    evidence: /tmp/integ-src/src/superclaude/cli/asks/relay.py:77-80, :315, :340
    recommendation: >-
      Assert relay.excluded_rows(payload) == frozenset() for the malformed cases and check() == 0 (not 1) when
      ask_coverage is not a dict.
  - id: T1-F4
    grade: Note
    task: Task 4
    claim: >-
      The single-line Grep for "no assistant record" misses the module docstring, where the phrase wraps across
      report.py:24-25 ("no assistant" / "record"), so the check can pass with that docstring unfixed.
    evidence: /tmp/integ-src/src/superclaude/cli/sweep/report.py:23-26
    recommendation: Use a multiline pattern (`no assistant\s+record`) or state that :24-25 is checked by reading.
  - id: T1-F5
    grade: Note
    task: Task 2
    claim: >-
      TranscriptTail.ask_coverage_excluded is never set by anything (probes cannot know the window; Task 3 sets it on
      SessionRow only), so the field is dead though the spec asks for it.
    evidence: /tmp/integ-src/src/superclaude/cli/sweep/probes.py:939-950; /tmp/integ-src/src/superclaude/cli/sweep/models.py:241-244
    recommendation: Drop the TranscriptTail field (spec Files line would change) or state in Task 2 it is reserved and always False.
  - id: T1-F6
    grade: Note
    task: Task 5
    claim: >-
      The consumer Grep for `"resolution"` over src/ also hits src/superclaude/pr_submit/conflicts.py and
      src/superclaude/cli/review/merge_cmd.py (unrelated to asks), so "no consumer outside store.py" needs a judgment.
    evidence: >-
      /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/pr_submit/conflicts.py:114;
      /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/merge_cmd.py:52
    recommendation: Record those two hits as unrelated in the ledger, or narrow the search to src/superclaude/cli plus ledger readers.
  - id: T1-F7
    grade: Note
    task: Task 1
    claim: >-
      WORKER-CONTRACT.md:145 says S14 covers "every open worker terminal"; the stale rule also excludes open terminals
      idle past the window, and the planned :157 sentence ("unjoined transcripts idle past the sweep window") does not
      say an open terminal can be left out, which the Amendment asked the sentence to name.
    evidence: >-
      /tmp/integ-src/src/superclaude/core/WORKER-CONTRACT.md:145, :157;
      /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md:63
    recommendation: >-
      Show the owner a :157 sentence that says an open terminal idle past the window (including a person-started
      session, and an Orca worker under T1-F1 option b) can be left out.
risks:
  - Orca-row join also depends on Orca answering; with Orca unreachable or a worker-list cut every worker transcript is unjoined, the stale rule applies, and the scan can still be complete because only "claude project "/"transcript " sources count (report.py:84).
  - The ask_id match uses path.stem (probes.py:935) while excluded_rows uses the last record's sessionId (probes.py:926-930, classify.py:1076); if they differ, a row first stored as orca:<dispatch> closes reply_observed, the error the design guards against.
  - Once closed as coverage_excluded and still unseen, an ask is never relayed again, even after Orca recovers or the row rejoins.
  - The window is the sweep's own window setting (6 h in the recheck); a shorter --window widens the exclusion.
self_confidence: 0.82
```

Reviewer's closing note: no edits, no commands; every cited line read from /tmp/integ-src except the tests/skills and pr_submit/review paths (this checkout). Did not confirm whether the two long-idle rows are in joins.left; that matters for T1-F1 option (a).

Orchestrator check of that open point (2026-12-10T21:56Z): /tmp/recheck/out/sweep-stdout.json gives the two rows the notes "Orca pane session, not in scoped Runs" / "earlier pane session not joinable (tab map keeps only the latest session)", not NOTE_TAIL_ONLY ("session start not observable: transcript tail only", classify.py:60); j.left is only set when a scoped Orca row matched (path A several rows at :819; path B at :776, :798, :801, reached only through the b_rows lookup and call at :822-830; line refs corrected after the calibrator noted :822-830 alone is the lookup, not the assignment), so neither row is in joins.left and option (a) would still exclude both.
