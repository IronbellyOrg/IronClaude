# Reviewer 2 brief (persona: qa, UC-1 pre-execution plan review)

Read-only: never edit, write, move or delete a file; no shell, no git. Audit the plan and the evidence below and return your card as text.

Persona instructions: Review coverage and acceptance: does every spec requirement land in a task with an acceptance criterion that would actually demonstrate it? Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

Grade each finding Blocking only when following the plan as written gives a wrong result, leaves a required deliverable out, or breaks safety; a real but non-blocking weakness is MAJOR with blocking false; wording is MINOR.

## T1 card excerpt

```yaml
coverage_assessment: 'Every source.md acceptance bullet maps to a task with a checkable criterion: Task 1 (owner go, stop rule, :150/:157 sentences), Task 2 (model fields), Task 3 (stale/fresh/Orca classify
  tests and construction hints), Task 4 (excluded_rows, sanitize, three exact-dict tests, CLI contract shape, wording), Task 5 (coverage_excluded closing, orca:D1 matched through session, file-name assumption,
  re-seen to pending, resolution-consumer Grep), Task 6 (defensive read, check()==1 with run_id None or single Run, no-Run closing, closing check). The INF-* rows listed as unmapped in coverage.yaml are
  low-ratio inferred matches (parsed_count 0), not real gaps; a manual pass finds no spec item without a task. All line numbers checked match the integration copy in /tmp/integ-src. The material gap is
  correctness: under the join path in force (path B) the stale rule reaches Orca workers (T1-F1).'
findings:
- id: T1-F1
  grade: Blocking (Decision)
  task: Task 3
  claim: 'Under JOIN_PATH "B" (the production join path), a transcript whose tail is cut is never joined to its Orca row: it goes to joins.left with NOTE_TAIL_ONLY and is emitted as an unjoined transcript:<sid>
    row. Because ask_coverage_unknown requires a cut tail, every coverage-unknown row lands in the unjoined loop and the Orca row gets tail=None -> ask_coverage_unknown=False. So "Orca-joined rows stay
    strict (:1056-1059)" protects nothing in production: any Orca worker idle past the window with a cut, reply-less tail is excluded and its unseen ask closes as coverage_excluded. The plan''s "stale Orca-joined
    row stays unknown" test can only be built in a shape production never produces (path A, or tail_complete=True with forced ask_coverage_unknown=True).'
  evidence: /tmp/integ-src/src/superclaude/cli/sweep/classify.py:40-42 (JOIN_PATH = "B"), :758-777 (cut tail -> j.left, never joined), :812-831, :1040 & :1056-1059 (tail None -> False), :1068-1075; /tmp/integ-src/src/superclaude/cli/sweep/probes.py:949
    (unknown requires not complete); /tmp/integ-src/tests/sweep/test_classify.py:1643-1650, :1672-1693 (incomplete tail leaves transcript:S unjoined)
  recommendation: 'Owner picks: (a) keep Orca workers strict - in classify.py unjoined loop exclude only when `stale and idx not in joins.left`, and add a path_b test in tests/sweep/test_classify.py where
    a stale cut tail tab-mapped to a Dispatch stays unknown/not excluded (first confirm from /tmp/recheck/out/sweep-stdout.json that 13857fc3 and 300123bf are not in joins.left, else the gate stays open);
    or (b) accept the reach and drop the "Orca-joined rows stay strict" claim from Constraints and Task 3 and make the Task 1 contract sentence say Orca workers'' sessions are covered too.'
- id: T1-F2
  grade: Medium
  task: Task 1
  claim: The acceptance runs tests/sweep/test_asks.py and tests/sweep/test_report.py claiming "both read the contract"; neither reads WORKER-CONTRACT.md (only comments name it). The contract is pinned verbatim
    by tests/skills/test_worker_contract.py (and others), which the Task 6 closing check (tests/sweep, tests/asks) also never runs, so the wording edit is unchecked.
  evidence: /tmp/integ-src/tests/sweep/test_asks.py:1; /tmp/integ-src/tests/sweep/test_report.py:562; /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_worker_contract.py:19, :289-316
  recommendation: Task 1 acceptance -> `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_confirmation_channels.py tests/issue_pipeline/test_brief.py
    -q`, and add them to the Task 6 closing check (no edits to them expected).
- id: T1-F3
  grade: Note
  task: Task 6
  claim: '"ask_coverage not a dict ... act like an empty set" can be misread as check() returning 1; coverage_unknown already returns True for non-dict ask_coverage, so check() returns 0.'
  evidence: /tmp/integ-src/src/superclaude/cli/asks/relay.py:77-80, :315, :340
  recommendation: Assert relay.excluded_rows(payload) == frozenset() for the malformed cases and check() == 0 (not 1) when ask_coverage is not a dict.
- id: T1-F4
  grade: Note
  task: Task 4
  claim: The single-line Grep for "no assistant record" misses the module docstring, where the phrase wraps across report.py:24-25 ("no assistant" / "record"), so the check can pass with that docstring
    unfixed.
  evidence: /tmp/integ-src/src/superclaude/cli/sweep/report.py:23-26
  recommendation: Use a multiline pattern (`no assistant\s+record`) or state that :24-25 is checked by reading.
- id: T1-F5
  grade: Note
  task: Task 2
  claim: TranscriptTail.ask_coverage_excluded is never set by anything (probes cannot know the window; Task 3 sets it on SessionRow only), so the field is dead though the spec asks for it.
  evidence: /tmp/integ-src/src/superclaude/cli/sweep/probes.py:939-950; /tmp/integ-src/src/superclaude/cli/sweep/models.py:241-244
  recommendation: Drop the TranscriptTail field (spec Files line would change) or state in Task 2 it is reserved and always False.
- id: T1-F6
  grade: Note
  task: Task 5
  claim: The consumer Grep for `"resolution"` over src/ also hits src/superclaude/pr_submit/conflicts.py and src/superclaude/cli/review/merge_cmd.py (unrelated to asks), so "no consumer outside store.py"
    needs a judgment.
  evidence: /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/pr_submit/conflicts.py:114; /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/merge_cmd.py:52
  recommendation: Record those two hits as unrelated in the ledger, or narrow the search to src/superclaude/cli plus ledger readers.
- id: T1-F7
  grade: Note
  task: Task 1
  claim: WORKER-CONTRACT.md:145 says S14 covers "every open worker terminal"; the stale rule also excludes open terminals idle past the window, and the planned :157 sentence ("unjoined transcripts idle
    past the sweep window") does not say an open terminal can be left out, which the Amendment asked the sentence to name.
  evidence: /tmp/integ-src/src/superclaude/core/WORKER-CONTRACT.md:145, :157; /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md:63
  recommendation: Show the owner a :157 sentence that says an open terminal idle past the window (including a person-started session, and an Orca worker under T1-F1 option b) can be left out.
```

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["INF-001"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-10T20:33:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/Coordinator projectPath=/home/coder/workspaces/worktrees/IronClaude/Coordinator. NOTE: that index is of this OLDER checkout, not of origin/integration; the plan's line numbers are integration lines. Use the integration hunks below (copied verbatim from /tmp/integ-src, an export of origin/integration f4aa02101) as the code of record; you may Read files under /tmp/integ-src/src and /tmp/integ-src/tests if present. Repo files in this checkout may differ from integration.

Plan under review (Read it whole): .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md

Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md

Design the spec says the plan must follow (its Amendment section overrides the parts above it; its relay-job parts are out of scope for this plan): .dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md

Re-measure on integration that motivated the narrowed scope: .dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/recheck-integration.md


### .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:1-54

```markdown
# Remediation: The ironclaude-ask-net Orca automation's precheck never exits 1

Goal: Apply the remaining part of the fix described in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/REPORT.md, on top of origin/integration (commit f4aa02101), so that `superclaude asks relay --check` can exit 1 when long-idle sessions that Orca does not track are the only thing holding ask coverage open.

## Summary

The precheck returns 0 on every run because the sweep never reports ask coverage as complete. origin/integration already contains two related fixes: issue 1142 reads the last 4 MiB of each transcript instead of 256 KiB, and issue 1263 finds the project's Run when no Run is bound. A read-only re-check with the integration code (/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/recheck-integration.md) found that the job's own relay sessions are no longer coverage-unknown, and that only two long-idle, unjoined transcripts (idle 7 and 14 days) still keep coverage incomplete. A simulation that excluded those two rows made the replayed check exit 1.

The fix that remains: an unjoined transcript row whose last activity is older than the sweep window and whose tail is cut with no human reply is excluded from ask coverage instead of being "coverage unknown"; the sweep reports such rows in `ask_coverage.excluded_rows`; and an excluded session's unseen pending ask is closed as `coverage_excluded`, never as an answer. The relay-job exclusion of the first plan is dropped. The full design with the reasons and rejected alternatives is in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md; its Amendment section governs the stale rule, and its relay-job parts no longer apply.

Constraints: the work is done on a branch based on origin/integration (line numbers below are from that commit); the precheck exit rule (WORKER-CONTRACT.md:157, fail open) stays; `TRANSCRIPT_TAIL` stays as integration sets it (4 MiB); Run discovery is not changed; Orca-joined rows stay strict (never excluded as stale). The owner's go on the contract sentence is asked for first: if it is refused, no code task runs.

Limits of the outcome: exit 1 also needs no live session without a human reply in its last 4 MiB, no unscanned transcript source and no undelivered ask; those still hold the gate by design. The fix reaches the automation only after a release and a Coder template update.

## Files

- `src/superclaude/core/WORKER-CONTRACT.md` (lines 150 and 157): one qualifying sentence each: ask coverage leaves out unjoined transcripts idle past the sweep window, and such a session's unseen ask is closed as `coverage_excluded`, which means no longer tracked by the ask net, not settled and not a reply. Needs the owner's go, asked for before any code change.
- `src/superclaude/cli/sweep/models.py`: a defaulted `ask_coverage_excluded: bool = False` field on `TranscriptTail` (field at :244) and `SessionRow` (field at :281); fix the comment at :242-243 to say "no human reply".
- `src/superclaude/cli/sweep/classify.py`: in `classify_all`, for unjoined transcript rows (loop at :1068-1093, `stale` at :1075, field at :1090) set `ask_coverage_unknown=tail.ask_coverage_unknown and not stale` and `ask_coverage_excluded=tail.ask_coverage_unknown and stale`; Orca-joined rows (:1056-1059) stay strict.
- `src/superclaude/cli/sweep/report.py`: `_ask_coverage` (:899-919) emits `excluded_rows` (sorted, sanitized like `unknown_rows`), `complete` unchanged; fix the "no assistant record" wording at :412, in the `_ask_coverage` docstring (:900-906) and in the module docstring (:23-26), keeping the `Ask coverage unknown` prefix that `relay.COVERAGE_MARK` matches.
- `src/superclaude/cli/asks/store.py`: `observe(..., excluded=frozenset())` keyword; an unseen, in-scope, pending row that matches `excluded` (its `row_id` is in the set, or its `ask_id` is `ask1:<sid>:...` and `transcript:<sid>` is in the set) closes with resolution `coverage_excluded` (never `reply_observed`); other rows unchanged; module and function docstrings name the new resolution.
- `src/superclaude/cli/asks/relay.py`: `_scan` (:308-323) reads `ask_coverage.excluded_rows` defensively (missing, non-dict `ask_coverage` or non-list value gives an empty set, never an exception) and passes it to `store.observe`.
- Tests: `tests/sweep/test_classify.py`, `tests/sweep/test_report.py`, `tests/sweep/test_cli_contract.py`, `tests/asks/test_asks.py`.

## Acceptance

- The owner's go on the contract sentence is recorded (time and words) before any code task; without it the work stops.
- A stale unjoined row with an unknown tail is excluded and not unknown, with or without a tab-map entry for its session; a fresh unjoined row stays unknown; a stale Orca-joined row stays unknown. Tests build tails with `dataclasses.replace` or direct `TranscriptTail(...)` construction and unjoined rows with `tab_map=()` and with `tab_map=(entry(sid),)`, because `tail()` (tests/sweep/test_classify.py:176-197) takes no coverage arguments and `_tail_result` (:1672-1677) always adds a tab-map entry.
- `_ask_coverage` with one excluded row and no unknown rows gives `complete: True` and that row id in `excluded_rows`; ids pass through `sanitize`.
- The three exact-dict tests in `tests/sweep/test_report.py` (:770-774, :783-787, :797-801) gain `"excluded_rows": []`; `tests/sweep/test_cli_contract.py` (:1051-1055) gains `"excluded_rows": [str]`; the report text still starts its coverage line with `Ask coverage unknown`.
- `observe(..., coverage_complete=True, excluded={"transcript:S9"})` closes the unseen pending `ask1:S9:...` row as `coverage_excluded` and `pending_relays` no longer lists it; on the same scan another session's unseen pending row closes as `reply_observed`; a row stored with `row_id` `orca:D1` and `ask_id` `ask1:S9:...` is matched through the session; with `coverage_complete=False` nothing closes; a `coverage_excluded` row seen again is pending again. The plan states the assumption that a transcript's file name equals its last record's `sessionId`.
- `check()` returns 1 when the payload's `ask_coverage` is complete with only excluded rows and nothing pending; the pending S9 row in that test is stored with `run_id` None or the payload carries a single Run in `scope.runs`; a no-Run pending row absent from a complete scan is closed and `check()` returns 1 in the same call; a missing, None, string or non-dict `ask_coverage`/`excluded_rows` never raises and behaves like an empty set.
- Existing positional `observe` callers keep working (tests/asks/test_asks.py and tests/paid/test_terminal_asks_real.py).
- Closing check: `git diff --name-only` against the base lists only the files above; `uv run pytest tests/sweep tests/asks -q` and `uv run ruff check src/superclaude/cli/sweep src/superclaude/cli/asks` pass; the project's type check runs on the changed modules if one is configured; the search for code that enumerates ask resolutions is recorded ("none outside store.py" at the time of planning).
- No new lint or type errors introduced.

## Review Feedback

Owner chose "Recheck" after the first plan's review; build on origin/integration (f4aa02101), which has the 4 MiB window (issue 1142) and Run discovery (issue 1263). Drop the relay-job exclusion (RELAY_SEND, is_relay_job, net.py, probes.py): no relay session is coverage-unknown with a 4 MiB window. Keep the stale-unjoined exclusion, excluded_rows, coverage_excluded closing, the defensive read, the model fields and the contract sentence. Ask for the owner's go on the contract sentence before any code task and stop if it is refused (review F5). Name the three exact-dict tests at tests/sweep/test_report.py :770-774, :783-787, :797-801 (review F2). Say how to build the classify tests (review F3). State the file-name-equals-sessionId assumption and test the orca:<dispatch> stored-row case (review F4). Fix the report.py module docstring too (review F7). Add the closing check for the file list, a type check if configured, and the recorded resolution-consumer search (review F8, F10). The S9 fixture uses run_id None or a single scoped Run (review F9). Constraints allow the named tests under tests/sweep/ and tests/asks/ (review F11). The Goal names its limits (review F12). Malformed excluded_rows reads as an empty set; switching to "unknown coverage" is a later owner decision (review F13).

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/audit.log
- Hypothesis card (chosen diagnosis, calibrated 0.80): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/tier2-root-cause-analyst-hypothesis.md
- Merged fix design: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md
- Integration re-check: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/recheck-integration.md
- First plan's pre-review: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/pre-TASK-WF-remediationSourc-20261210-203244-20261210203553/REPORT.md
- Impact report (same symbols, same index): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/impact/impact.md

## Pipeline Hardening
pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
```

### src/superclaude/cli/sweep/probes.py:935-950 (origin/integration f4aa02101)

```python
    asks = detect_asks(parsed, path.stem, parse_time) if readable else ()
    # A cut tail is known only when a person's reply is in it: a worker's own later messages
    # settle no ask, so an unsettled ask can sit before the cut (WORKER-CONTRACT.md S14).
    saw_reply = has_human_reply(parsed)
    return TranscriptTail(
        path=path,
        session_id=session_id,
        readable=readable,
        last_record_ts=last_ts if readable else None,
        first_record_ts=min(stamps) if readable and stamps else None,
        tail_complete=complete,
        mtime=mtime,
        project_key=path.parent.name,
        asks=asks,
        ask_coverage_unknown=readable and not complete and not saw_reply,
    )
```

### src/superclaude/cli/sweep/models.py:236-245 (origin/integration f4aa02101)

```python
    # True when the read began at byte 0, so the first complete record is the file's first.
    tail_complete: bool
    mtime: datetime
    project_key: str
    # Open asks found in the tail (issue 980); empty when none, and for every older caller.
    asks: tuple[AskEvidence, ...] = ()
    # True when the tail is cut and holds no assistant record, so an ask could be outside it:
    # "ask coverage unknown", never "no ask".
    ask_coverage_unknown: bool = False

```

### src/superclaude/cli/sweep/models.py:276-282 (origin/integration f4aa02101)

```python
    evidence_packet: str = "unknown"
    tests_review: str | None = None
    # Open asks read from this session's transcript tail (issue 980); empty for every row
    # built without a readable tail. The ask id is the dedupe key across rows and channels.
    asks: tuple[AskEvidence, ...] = ()
    ask_coverage_unknown: bool = False

```

### src/superclaude/cli/sweep/classify.py:1044-1094 (origin/integration f4aa02101)

```python
            id=o.dispatch,
            person_started=False if tail is not None else None,
            orca=o,
            contract=contract,
            transcript_path=tail.path if tail is not None else None,
            transcript_readable=tail.readable if tail is not None else None,
            last_activity=last,
            gate_policy=_gate_policy(o.task_spec_text),
            row_id=f"orca:{o.dispatch}",
            lifecycle=_lifecycle(o),
            health=_health(contract),
            result=_result(contract),
            asks=tail.asks if tail is not None else (),
            ask_coverage_unknown=tail.ask_coverage_unknown
            if tail is not None
            else False,
        )
        forced = list(joins.forced.get(o.dispatch, ()))
        if o.dispatch in conflicts:
            forced.insert(0, NOTE_DUPLICATE_DISPATCH)
        forced += _source_flags(inp.sources, o.dispatch, tail.path if tail else None)
        info = tuple(joins.row_notes.get(o.dispatch, ()))
        built.append((row, info, _unique(forced), source))

    for idx, tail in enumerate(ordered):
        if idx in joins.taken:
            continue
        entries = [e for e in inp.tab_map if e.session_id == tail.session_id]
        person, notes = _person_origin(idx, bool(entries), joins, guard)
        last, source = _last_activity(tail)
        age_ok = person is True and last <= ctx.now
        stale = last < ctx.window_start
        sid = tail.session_id if tail.session_id is not None else tail.path.stem
        row = SessionRow(
            id=sid,
            person_started=person,
            orca=None,
            contract=None,
            transcript_path=tail.path,
            transcript_readable=tail.readable,
            last_activity=last,
            gate_policy=None,
            row_id=f"transcript:{sid}",
            freshness=("stale" if stale else "fresh") if age_ok else "unknown",
            freshness_age_s=int((ctx.now - last).total_seconds()) if age_ok else None,
            asks=tail.asks,
            ask_coverage_unknown=tail.ask_coverage_unknown,
        )
        flags = _source_flags(inp.sources, None, tail.path)
        built.append((row, notes, flags, source))

```

### src/superclaude/cli/sweep/report.py:20-28 (origin/integration f4aa02101)

```python
delivery limit) and ``lapsed`` (True when the last scan is older than the limit, None when it
is unknown), so a lapsed monitor shows on the dashboard as well as in the report.

JSON v1 key ``ask_coverage`` (issue 757, additive): ``complete`` (False when an ask could have been
missed), ``unknown_rows`` (sorted ids of rows whose transcript tail was cut with no assistant
record in it) and ``unscanned_sources`` (sanitized names of unscanned Claude project and
transcript sources). The ask relay reads it instead of the report text.

JSON v1 key ``rows[].detail`` (issue 706, additive): ``worktree_path``, ``branch``, ``origin_repo``,
```

### src/superclaude/cli/sweep/report.py:405-415 (origin/integration f4aa02101)

```python
        out.append(ASKS_NONE)
    unknown = sorted(r.row.row_id for r in result.rows if r.row.ask_coverage_unknown)
    out += ["", ASKS_LIMIT_LINE]
    if ctx.last_scan_at is None:
        out.append(NO_SCAN_LINE)
    if unknown:
        out.append(
            "Ask coverage unknown (tail cut, no assistant record in it): "
            + sanitize(", ".join(unknown))
        )
    return "\n".join(out)
```

### src/superclaude/cli/sweep/report.py:896-921 (origin/integration f4aa02101)

```python
    }


def _ask_coverage(result: SweepResult) -> dict[str, object]:
    """Whether this sweep read every transcript tail an ask could be in (issue 757, decision B).

    ``unknown_rows``: sorted ids of the rows whose tail was cut with no assistant record in it
    (the rows behind the report's "Ask coverage unknown" line). ``unscanned_sources``: the
    sanitized names of the transcript sources the sweep did not scan. ``complete`` is True only
    when both are empty. ``superclaude asks relay`` reads this instead of the report text.
    """
    unknown = sorted(
        sanitize(r.row.row_id) for r in result.rows if r.row.ask_coverage_unknown
    )
    unscanned = [
        name
        for name in (sanitize(s.name) for s in result.sources if s.unscanned)
        if name.startswith(ASK_SOURCE_PREFIXES)
    ]
    return {
        "complete": not unknown and not unscanned,
        "unknown_rows": unknown,
        "unscanned_sources": unscanned,
    }


```

### src/superclaude/cli/asks/store.py:1-20 (origin/integration f4aa02101)

```python
"""The ask ledger of ``superclaude asks relay`` (issue 980, decision record section 1.5).

One JSON file outside the repository, ``$XDG_STATE_HOME/superclaude/asks.json``, with its own
sidecar lock ``asks.lock`` (the run ledger's lock is never taken). It remembers which open asks
the sweep saw, which were relayed to the coordinator and which were resolved, so an ask is
relayed once however many scans see it.

States, two separate fields:

* delivery: ``open`` (seen, not sent), ``relaying`` (a pass is sending it), ``delivered`` (the
  send was accepted), ``uncertain`` (a send failed or a ``relaying`` pass never finished: it is
  retried with the same id and reported as "duplicate possible", and never counts as answered);
* resolution: ``pending``, ``reply_observed`` (the ask left the sweep after a complete scan),
  ``cancelled`` and ``closed_unanswered`` (reserved for the writers that know).

The same id with a different payload is quarantined (``conflict``): it is never sent again.
"""

from __future__ import annotations

```

### src/superclaude/cli/asks/store.py:85-147 (origin/integration f4aa02101)

```python
def observe(
    path: Path,
    asks: list[dict],
    now: datetime,
    coverage_complete: bool,
    run_id: str | None = None,
) -> dict:
    """Record the asks of one scan; return ``{"new": [...], "resolved": [...]}`` (ask ids).

    A pending ask that is missing from a COMPLETE scan becomes ``reply_observed``; with unknown
    coverage no row is ever closed. A reappearing resolved ask is pending again. The ledger is
    shared by every Run, so a row remembers the Run of the scan that saw it and only a scan of
    that same Run (or a row with no Run) can close it: another Run's scan never saw it.
    """
    stamp = iso_utc(now)
    new: list[str] = []
    resolved: list[str] = []
    with locked(path, lock_name=LOCK_NAME):
        data = read_store(path)
        rows = data["asks"]
        seen = set()
        for ask in asks:
            ask_id = ask["ask_id"]
            seen.add(ask_id)
            digest = payload_hash(ask)
            row = rows.get(ask_id)
            if row is None:
                rows[ask_id] = {
                    "ask_id": ask_id,
                    "kind": ask.get("kind"),
                    "row_id": ask.get("row_id"),
                    "question": ask.get("question"),
                    "options": ask.get("options") or [],
                    "payload_hash": digest,
                    "first_seen": stamp,
                    "last_seen": stamp,
                    "run_id": run_id,
                    "delivery": "open",
                    "resolution": "pending",
                }
                new.append(ask_id)
                continue
            row["last_seen"] = stamp
            if run_id is not None:
                row["run_id"] = run_id
            if row.get("payload_hash") != digest:
                row["conflict"] = True  # quarantined: never sent again
            if row.get("resolution") != "pending":
                row["resolution"] = "pending"
                row.pop("resolved_at", None)
        if coverage_complete:
            for ask_id, row in rows.items():
                in_scope = row.get("run_id") in (None, run_id)
                if (
                    ask_id not in seen
                    and in_scope
                    and row.get("resolution") == "pending"
                ):
                    row["resolution"] = "reply_observed"
                    row["resolved_at"] = stamp
                    resolved.append(ask_id)
        write_atomic(path, data)
    return {"new": new, "resolved": resolved}
```

### src/superclaude/cli/asks/relay.py:70-97 (origin/integration f4aa02101)

```python
def coverage_unknown(payload: dict) -> bool:
    """True when an ask may sit outside a cut transcript tail or an unread source, or this cannot be told.

    The sweep's own ``ask_coverage`` key decides when it is there (issue 757); a malformed value
    counts as unknown. A payload from an older sweep has no such key, so the report text and the
    sources list are read as before.
    """
    if "ask_coverage" in payload:
        coverage = payload["ask_coverage"]
        complete = coverage.get("complete") if isinstance(coverage, dict) else None
        return complete is not True
    try:
        text = Path(payload["report_path"]).read_text(encoding="utf-8")
    except (KeyError, OSError, TypeError):
        return True  # fail open: an unreadable report is unknown coverage
    if COVERAGE_MARK in text:
        return True
    # A transcript or project folder that could not be read leaves no tail and no marker, so its
    # asks would look answered: any such unscanned source makes the coverage unknown.
    sources = payload.get("sources")
    if not isinstance(sources, list):
        return True
    return any(
        isinstance(s, dict)
        and s.get("unscanned")
        and str(s.get("name", "")).startswith(ASK_SOURCE_PREFIXES)
        for s in sources
    )
```

### src/superclaude/cli/asks/relay.py:308-342 (origin/integration f4aa02101)

```python
def _scan(
    sweep: Sweep, ledger_file: Path, now: datetime
) -> tuple[dict | None, bool, str]:
    """One scan: observe its asks and record a complete scan. ``(payload, complete, reason)``."""
    payload, reason = sweep()
    if payload is None:
        return None, False, reason
    complete = not coverage_unknown(payload)
    store.observe(
        ledger_file,
        own_project_asks(payload),
        now,
        coverage_complete=complete,
        run_id=single_run(payload),
    )
    return payload, complete, "" if complete else "ask coverage unknown"


def check(
    now: datetime,
    ledger_file: Path,
    run_ledger_file: Path,
    sweep: Sweep = run_sweep,
) -> int:
    """The precheck exit code: 0 to run the relay agent, 1 only when a complete scan found nothing."""
    try:
        payload, complete, _ = _scan(sweep, ledger_file, now)
        if payload is None:
            return 0
        if complete:
            run_ledger.record_scan(run_ledger_file, now)
        pending = store.pending_relays(ledger_file, now, single_run(payload))
        return 0 if (pending or not complete) else 1
    except (LockTimeout, OSError, ValueError, KeyError, TypeError):
        return 0  # fail open: an error is never "nothing to relay"
```

### src/superclaude/core/WORKER-CONTRACT.md:148-158 (origin/integration f4aa02101)

```markdown
- The coordinator never answers an S14 ask by assumption and never treats it as covered by an earlier grant, ruling or approval. Only the person's own answer (WC-3, WC-17) settles it. A person-started session is never messaged (WC-16); its ask goes to the person only. Standing order O4 does not reach it: a worker's permission prompt and a DECISION NEEDED line still go to the person.
- **One ask, one relay.** The ask id is the dedupe key (WC-20). An ask that also arrived as a `question` on the Dispatch channel is one ask: the coordinator relays it once. The polling channel suppresses its own relay for an ask only while a durable delivery receipt for that id exists; with no receipt, polling relays it, so a lost push cannot leave an ask unseen.
- **What counts as answered.** A selection is answered by its own `tool_result`. A marker ask stops being pending only when a later human user record (not a `tool_result`, not an injected system record) appears; the coordinator then records "reply observed; no longer pending; never approved", because approval is only the WC-17 check. A worker's own later message, a coordinator message, elapsed time and a bare `continue` settle nothing. A pending ask is re-reported every 15 minutes.
- **Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt, and the marker words inside a quote, a code fence or a tool result. They show on a screen read as plain `❯ <text>`, so a screen read never opens or settles an ask; it may only add context to one the transcript opened.

**Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is a recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes (`*/5 * * * *`, which is more often than the 10 minute delivery limit needs), and never a Monitor or a wait held in one session's memory.

- **Created once, by command.** `superclaude asks install-net --workspace <the coordinator's worktree selector>` creates it, and only after the owner's go in chat. The command is idempotent: it creates the job only when none by that name exists, so running it again after the job was deleted defines a new job for the next run.
- **It re-arms itself.** Orca runs the job on its own schedule, so no session re-arms it after an expiry. What can lapse is the job itself (deleted, disabled, or Orca closed), and that is made visible, not hidden.
- **The precheck never reads a failure as nothing to relay.** `superclaude asks relay --check` exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing. The agent the job starts runs `superclaude asks relay --send`: it relays each ask once to the Run's inbox as a `status` message with the subject `Ask relay` (an `escalation` is refused by Orca from a sender that is no active Dispatch) whose first line is `[ASK-RELAY] <ask id>` (S14), and it records the time of a complete scan in the run ledger.
- **A lapse shows.** The `/sc:sweep` report prints `Last complete ask scan: <time>` and, when that time is older than the 10 minute delivery limit, the line `last sweep older than the delivery limit`, in its header and its footer; its JSON carries the same under `safety_net`, so the dashboard shows it. Every coordinator start and wake runs `superclaude asks net-status`; when it reports the job missing, disabled or the last scan older than 10 minutes, the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`.
```

## Coverage slice

| Requirement | Quote (verbatim, source.md) | Matched task | Method | Ratio |
|---|---|---|---|---|

| INF-001 (source.md:3) | so that `superclaude asks relay --check` can exit 1 when long-idle sessions that Orca does not track are the only thing holding ask coverage open | none | none | 0.4706 |

| INF-002 (source.md:3) | on top of origin/integration (commit f4aa02101) | none | none | 0.4 |

| INF-003 (source.md:9) | an unjoined transcript row whose last activity is older than the sweep window and whose tail is cut with no human reply is excluded from ask coverage instead of being "coverage unknown" | Task 3 | containment | 0.7 |

| INF-004 (source.md:9) | the sweep reports such rows in `ask_coverage.excluded_rows` | Task 4 | containment | 0.6667 |

| INF-005 (source.md:9) | an excluded session's unseen pending ask is closed as `coverage_excluded`, never as an answer | Task 5 | containment | 0.7 |

| INF-006 (source.md:9) | The relay-job exclusion of the first plan is dropped. | none | none | 0.3333 |

| INF-007 (source.md:9) | its Amendment section governs the stale rule, and its relay-job parts no longer apply. | none | none | 0.3 |

| INF-008 (source.md:11) | the work is done on a branch based on origin/integration (line numbers below are from that commit) | none | none | 0.2 |

| INF-009 (source.md:11) | the precheck exit rule (WORKER-CONTRACT.md:157, fail open) stays | none | none | 0.4 |

| INF-010 (source.md:11) | `TRANSCRIPT_TAIL` stays as integration sets it (4 MiB) | none | none | 0.5 |

| INF-011 (source.md:11) | Run discovery is not changed | Task 6 | containment | 1.0 |

| INF-012 (source.md:11) | Orca-joined rows stay strict (never excluded as stale) | Task 3 | containment | 0.75 |

| INF-013 (source.md:11) | The owner's go on the contract sentence is asked for first: if it is refused, no code task runs. | Task 1 | containment | 0.7273 |

| INF-014 (source.md:13) | exit 1 also needs no live session without a human reply in its last 4 MiB, no unscanned transcript source and no undelivered ask; those still hold the gate by design. | none | none | 0.35 |

| INF-015 (source.md:17) | one qualifying sentence each: ask coverage leaves out unjoined transcripts idle past the sweep window | Task 1 | containment | 0.9231 |

| INF-016 (source.md:17) | such a session's unseen ask is closed as `coverage_excluded`, which means no longer tracked by the ask net, not settled and not a reply. | Task 1 | containment | 0.8667 |

| INF-017 (source.md:17) | Needs the owner's go, asked for before any code change. | none | none | 0.5 |

| INF-018 (source.md:18) | a defaulted `ask_coverage_excluded: bool = False` field on `TranscriptTail` (field at :244) and `SessionRow` (field at :281) | Task 2 | containment | 0.9091 |

| INF-019 (source.md:18) | fix the comment at :242-243 to say "no human reply" | Task 2 | containment | 1.0 |

| INF-020 (source.md:19) | set `ask_coverage_unknown=tail.ask_coverage_unknown and not stale` | Task 3 | containment | 1.0 |

| INF-021 (source.md:19) | `ask_coverage_excluded=tail.ask_coverage_unknown and stale` | Task 2 | containment | 1.0 |

| INF-022 (source.md:19) | Orca-joined rows (:1056-1059) stay strict. | Task 3 | containment | 0.7143 |

| INF-023 (source.md:20) | `_ask_coverage` (:899-919) emits `excluded_rows` (sorted, sanitized like `unknown_rows`) | Task 4 | containment | 0.7778 |

| INF-024 (source.md:20) | `complete` unchanged | Task 1 | containment | 1.0 |

| INF-025 (source.md:20) | fix the "no assistant record" wording at :412, in the `_ask_coverage` docstring (:900-906) and in the module docstring (:23-26) | Task 4 | containment | 0.9231 |

| INF-026 (source.md:20) | keeping the `Ask coverage unknown` prefix that `relay.COVERAGE_MARK` matches | Task 4 | containment | 1.0 |

| INF-027 (source.md:21) | `observe(..., excluded=frozenset())` keyword | Task 5 | containment | 1.0 |

| INF-028 (source.md:21) | an unseen, in-scope, pending row that matches `excluded` (its `row_id` is in the set, or its `ask_id` is `ask1:<sid>:...` and `transcript:<sid>` is in the set) | Task 5 | containment | 1.0 |

| INF-029 (source.md:21) | closes with resolution `coverage_excluded` (never `reply_observed`) | Task 5 | containment | 0.8 |

| INF-030 (source.md:21) | other rows unchanged | Task 1 | containment | 0.6667 |

| INF-031 (source.md:21) | module and function docstrings name the new resolution | Task 5 | containment | 0.8333 |

| INF-032 (source.md:22) | `_scan` (:308-323) reads `ask_coverage.excluded_rows` defensively (missing, non-dict `ask_coverage` or non-list value gives an empty set, never an exception) | Task 6 | containment | 0.6316 |

| INF-033 (source.md:22) | and passes it to `store.observe` | Task 5 | containment | 1.0 |

| INF-034 (source.md:23) | Tests: `tests/sweep/test_classify.py`, `tests/sweep/test_report.py`, `tests/sweep/test_cli_contract.py`, `tests/asks/test_asks.py`. | Task 1 | containment | 0.8235 |

| INF-035 (source.md:27) | The owner's go on the contract sentence is recorded (time and words) before any code task | Task 1 | containment | 0.8182 |

| INF-036 (source.md:27) | without it the work stops. | none | none | 0.0 |

| INF-037 (source.md:28) | A stale unjoined row with an unknown tail is excluded and not unknown, with or without a tab-map entry for its session | Task 3 | containment | 1.0 |

| INF-038 (source.md:28) | a fresh unjoined row stays unknown | Task 3 | containment | 1.0 |

| INF-039 (source.md:28) | a stale Orca-joined row stays unknown | Task 3 | containment | 1.0 |

| INF-040 (source.md:28) | Tests build tails with `dataclasses.replace` or direct `TranscriptTail(...)` construction and unjoined rows with `tab_map=()` and with `tab_map=(entry(sid),)` | Task 3 | containment | 0.9286 |

| INF-041 (source.md:29) | `_ask_coverage` with one excluded row and no unknown rows gives `complete: True` and that row id in `excluded_rows` | Task 4 | containment | 1.0 |

| INF-042 (source.md:29) | ids pass through `sanitize` | Task 4 | containment | 1.0 |

| INF-043 (source.md:30) | The three exact-dict tests in `tests/sweep/test_report.py` (:770-774, :783-787, :797-801) gain `"excluded_rows": []` | Task 4 | containment | 0.9375 |

| INF-044 (source.md:30) | `tests/sweep/test_cli_contract.py` (:1051-1055) gains `"excluded_rows": [str]` | Task 4 | containment | 0.8889 |

| INF-045 (source.md:30) | the report text still starts its coverage line with `Ask coverage unknown` | Task 4 | containment | 0.7778 |

| INF-046 (source.md:31) | `observe(..., coverage_complete=True, excluded={"transcript:S9"})` closes the unseen pending `ask1:S9:...` row as `coverage_excluded` and `pending_relays` no longer lists it | Task 5 | containment | 1.0 |

| INF-047 (source.md:31) | on the same scan another session's unseen pending row closes as `reply_observed` | Task 5 | containment | 1.0 |

| INF-048 (source.md:31) | a row stored with `row_id` `orca:D1` and `ask_id` `ask1:S9:...` is matched through the session | Task 5 | containment | 1.0 |

| INF-049 (source.md:31) | with `coverage_complete=False` nothing closes | Task 5 | containment | 1.0 |

| INF-050 (source.md:31) | a `coverage_excluded` row seen again is pending again | Task 5 | containment | 1.0 |

| INF-051 (source.md:31) | The plan states the assumption that a transcript's file name equals its last record's `sessionId`. | Task 5 | containment | 0.75 |

| INF-052 (source.md:32) | `check()` returns 1 when the payload's `ask_coverage` is complete with only excluded rows and nothing pending | Task 6 | containment | 0.9167 |

| INF-053 (source.md:32) | the pending S9 row in that test is stored with `run_id` None or the payload carries a single Run in `scope.runs` | Task 6 | containment | 0.7692 |

| INF-054 (source.md:32) | a no-Run pending row absent from a complete scan is closed and `check()` returns 1 in the same call | Task 6 | containment | 1.0 |

| INF-055 (source.md:32) | a missing, None, string or non-dict `ask_coverage`/`excluded_rows` never raises and behaves like an empty set | Task 6 | containment | 0.7692 |

| INF-056 (source.md:33) | Existing positional `observe` callers keep working (tests/asks/test_asks.py and tests/paid/test_terminal_asks_real.py). | Task 5 | containment | 0.7857 |

| INF-057 (source.md:34) | Closing check: `git diff --name-only` against the base lists only the files above | Task 6 | containment | 0.6667 |

| INF-058 (source.md:34) | `uv run pytest tests/sweep tests/asks -q` and `uv run ruff check src/superclaude/cli/sweep src/superclaude/cli/asks` pass | Task 6 | containment | 1.0 |

| INF-059 (source.md:34) | the project's type check runs on the changed modules if one is configured | Task 6 | containment | 1.0 |

| INF-060 (source.md:34) | the search for code that enumerates ask resolutions is recorded | none | none | 0.5 |

| INF-061 (source.md:35) | No new lint or type errors introduced. | none | none | 0.4 |

| INF-062 (source.md:39) | Drop the relay-job exclusion (RELAY_SEND, is_relay_job, net.py, probes.py) | none | none | 0.4 |

| INF-063 (source.md:39) | Constraints allow the named tests under tests/sweep/ and tests/asks/ (review F11). | none | none | 0.5 |

| INF-064 (source.md:39) | Malformed excluded_rows reads as an empty set; switching to "unknown coverage" is a later owner decision (review F13). | none | none | 0.3077 |

| INF-065 (source.md:54) | Downstream stages must not re-green a blocked/advisory closure | none | none | 0.0 |
