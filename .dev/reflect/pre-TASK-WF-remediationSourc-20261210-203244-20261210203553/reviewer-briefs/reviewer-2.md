# Reviewer 2 brief (persona: qa, UC-1 pre-execution plan review)

Read-only: never edit, write, move or delete a file; no shell, no git. Audit the plan and the evidence below and return your card as text.

Persona instructions: Review coverage and acceptance: does every spec requirement and every Amendment point land in a task with an acceptance criterion that would actually demonstrate it? Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

Grade each finding Blocking only when following the plan as written gives a wrong result, leaves a required deliverable out, or breaks safety; a real but non-blocking weakness is MAJOR with blocking false; wording is MINOR.

## T1 card excerpt

```yaml
coverage_assessment: 'Every item in the spec''s Files and Acceptance lists, and every point of the design''s Amendment, maps to a task. The mapping is RELAY_SEND and is_relay_job plus the byte-identical
  PROMPT to Task 2; the tail exclusion to Task 3; `and not stale` for unjoined rows only, with Orca-joined rows kept strict, to Task 4; excluded_rows and the wording fix to Task 5; `coverage_excluded`,
  the keyword `excluded` with a default, and matching by session to Task 6; the defensive read to Task 7; and the contract line, gated on the owner''s go, to Task 8. I checked the code against the plan
  and found the main logic correct. Ledger row_ids and the sweep''s excluded_rows ids are both `sanitize(r.row.row_id)` (report.py:908, :1005), so they match. check() can reach 1, because payload_of sets
  scope.runs=[RUN] and pending_relays filters on (None, run_id) (relay.py:211-214, store.py:150-160). The plan''s PROMPT literal equals net.py:22-25 byte for byte. Nothing outside store.py enumerates resolution
  values; the only uses are store.py and tests that assert reply_observed (tests/asks/test_asks.py:185, tests/paid/test_terminal_asks_real.py:351, :671). No sweep module imports cli.asks, so importing RELAY_SEND
  into net.py makes no import cycle. Three spec items have no explicit check in any task: "limited to the files listed", "no new type errors" (only ruff runs) and the design''s "check every resolution consumer"
  step. The stale rule can exclude a session that is still open; the Amendment accepts this, and Task 4''s comment and Task 8 name it. The gaps are in the test instructions, not the logic. Two would make
  tests fail if followed as written.'
findings:
- id: T1-F1
  grade: Medium
  task: Task 3
  claim: Task 3 says to build the cut-tail tests with the `_tail` helper "with padding so the tail is cut". That helper writes the records first and appends the padding after them. A pad big enough to cut
    the file therefore pushes the relay Bash tool_use out of the last 256 KiB. is_relay_job then sees no command, and the "exact RELAY_SEND gives unknown False / excluded True" test fails even when the
    code is right. The other two cases in that test would pass without testing anything.
  evidence: tests/sweep/test_asks.py:70-85 (the helper appends filler after the records); tests/sweep/test_asks.py:436-448 (the existing cut test puts large records before the final ones instead); probes.py:972-980
    (only the last TRANSCRIPT_TAIL bytes are kept)
  recommendation: In Task 3, tell the implementer to put the relay Bash tool_use record after the padding. Either add a `pad_before` option to `_tail` or write the file the way test_a_cut_tail_is_known_only_when_a_person_replied_in_it
    does (large records first). Also assert `tail.tail_complete is False`, and assert that `is_relay_job` is True on the records that were actually read.
- id: T1-F2
  grade: Medium
  task: Task 5
  claim: Three existing tests compare the whole `ask_coverage` dict with `==` against a dict of three keys. Adding `excluded_rows` breaks all three. Task 5 names only test_cli_contract.py:1051-1055 as needing
    an update, and its other acceptance criteria imply the existing report tests pass unchanged.
  evidence: tests/sweep/test_report.py:768-774, :777-787, :790-801 (exact dict equality); report.py:915-919 (today's three keys)
  recommendation: 'Add to Task 5: update the expected dicts in test_report.py:770, :783 and :797 to include `"excluded_rows": []`. Verify with `uv run pytest tests/sweep/test_report.py -q`. tests/observe/test_sweepfile.py:151-159
    only stores a coverage dict and does not read it strictly, so it needs no change.'
- id: T1-F3
  grade: Note
  task: Task 4
  claim: The `tail()` builder and `_tail_result` in test_classify.py accept no `ask_coverage_unknown` or `ask_coverage_excluded` argument. `_tail_result` also always adds a tab-map entry and joins its tail
    to an Orca row. So the planned tests, including stale unjoined rows "with or without a tab-map entry", cannot be built with these helpers as they are.
  evidence: tests/sweep/test_classify.py:176-197 (tail builder parameters), :1672-1680 (_tail_result fixes tab_map=(entry("S"),)), :135-144 (make_ctx with a 6 h window)
  recommendation: In Task 4, say to extend `tail()` with `**kw` passed to TranscriptTail, or to use `dataclasses.replace`, and to build unjoined rows with `sweep_input(..., orca_rows=(), tab_map=())` and
    `tab_map=(entry(sid),)`, not with `_tail_result`.
- id: T1-F4
  grade: Note
  task: Task 6
  claim: The list of existing positional `observe` callers has stale line numbers and misses one caller. The real lines are test_asks.py:163, 164, 175, 176, 181, 192, 193, 204, 225, 495, 613, 617, 623 and
    632, plus paid tests :692 and :711. The plan cites :161-229, :493, :610, :629 and paid :649.
  evidence: Grep `observe\(` over the repo (tests/asks/test_asks.py:163-632; tests/paid/test_terminal_asks_real.py:692, :711); store.py:85-91
  recommendation: Correct the citations in Task 6. The behaviour is not affected, because the new parameter is a keyword with a default.
- id: T1-F5
  grade: Note
  task: Task 6
  claim: The plan's match by session compares `ask1:<sid>` with `transcript:<sid>`, but the two sides take the sid from different places. In the ask id it is `path.stem` (probes.py:933). In the row id it
    is the sessionId of the tail's last complete record (probes.py:927-928, classify.py:1076). When these differ (a transcript file that holds another session's records), the session match misses. An ask
    stored under `orca:<dispatch>` would then close as reply_observed, the very case Amendment point 3 is meant to prevent.
  evidence: probes.py:924-933; classify.py:1076, :1086; sweep/asks.py:140, :198, :317 (ask ids embed the passed session_id); store.py:112-134
  recommendation: In Task 6, add a test or a one-line comment stating the assumption stem == sessionId. Optionally also match on the row's own transcript stem. At minimum, list it as a known limit in the
    plan.
- id: T1-F6
  grade: Note
  task: Task 5
  claim: The module docstring of report.py repeats the wrong "no assistant record" wording and the plan does not fix it. Task 5 fixes only :411-413 and the `_ask_coverage` docstring. The new `excluded_rows`
    key is also missing from the JSON key docs at that spot.
  evidence: report.py:23-26, :412, :902; models.py:242-243
  recommendation: Extend Task 5 to rewrite report.py:23-26 so it says "no human reply" and documents `excluded_rows`. Check with Grep that "no assistant record" no longer appears under src/superclaude/cli/sweep.
- id: T1-F7
  grade: Note
  task: plan-wide
  claim: 'Three spec acceptance items have no check in any task: "change limited to the files listed under Files", "no new type errors" (Task 7 runs ruff but no type checker), and the design''s "check every
    consumer that enumerates resolutions". I ran the resolution check myself and found no consumer outside store.py.'
  evidence: source.md:37-38; merged-output.md:26, :41; Grep `reply_observed|closed_unanswered` outside .dev (store.py:13-14, :94, :143 and tests only)
  recommendation: 'Add a closing step, or a criterion under Task 7: `git diff --name-only` lists only the spec''s files and tests; the project''s type check runs on the changed modules if one is configured;
    record the result of the resolution-consumer search.'
```

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-10T20:33:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/Coordinator projectPath=/home/coder/workspaces/worktrees/IronClaude/Coordinator

Plan under review (Read it whole): .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-203244/TASK-WF-remediationSourc-20261210-203244.md

Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-203244/source.md

Design the spec says the plan must follow (its Amendment section overrides the parts above it): .dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md


### .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-203244/source.md:1-51

```markdown
# Remediation: The ironclaude-ask-net Orca automation's precheck never exits 1

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/REPORT.md

## Summary

The precheck (`superclaude asks relay --check`) returns 0 on every run because the sweep never reports ask coverage as complete. The job's own relay sessions are the main reason: each one writes an ~800 KB transcript whose only person-like record (the job prompt) sits before the 256 KiB part the sweep reads, so every relay session is counted as "might hide an unanswered question", which starts the next relay session. Old finished sessions add to it. A stuck question with no Run (issue 1263's area) also held the gate, but it is no longer detected and would close on the first complete scan. A simulation of the fix left only live sessions without a recent human reply holding the gate (by design); exit 1 itself was not demonstrated while such sessions were running. The fix narrows what counts as "coverage unknown": skip the job's own sessions (exact command match) and unjoined transcripts idle past the 6 h sweep window, and close an excluded session's unseen question as `coverage_excluded`, never as answered.

The full merged design, with the reasons for each choice and the rejected alternatives, is in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md. The plan must follow it.

Constraints carried from the report: the precheck exit rule (WORKER-CONTRACT.md:157, fail open) stays; `TRANSCRIPT_TAIL` (256 KiB) is not changed (issue 1142 hold); Run discovery for unbound relay sessions stays with issue 1263; Orca-joined rows stay strict (never excluded as stale). The installed Orca job's prompt text must stay byte-identical so the job needs no recreation.

## Files

- `src/superclaude/cli/sweep/asks.py`: add the constant `RELAY_SEND = "superclaude asks relay --send"` and `is_relay_job(parsed)`, true only when an assistant Bash tool_use command, trimmed, equals `RELAY_SEND`.
- `src/superclaude/cli/asks/net.py`: build `PROMPT` from `RELAY_SEND`, text unchanged.
- `src/superclaude/cli/sweep/probes.py`: in `_tail_from_bytes` (line 947 today) add `and not is_relay_job(parsed)` to the `ask_coverage_unknown` expression, and mark the tail excluded.
- `src/superclaude/cli/sweep/classify.py`: in `classify_all` (line 1090 today) add `and not stale` for unjoined rows only (Orca-joined rows handled at line 1057 stay strict); mark such a row excluded.
- `src/superclaude/cli/sweep/report.py`: `_ask_coverage` emits `ask_coverage.excluded_rows` (sorted, sanitized like `unknown_rows`); fix the "no assistant record" wording (lines 412 and 902 today) to say "no human reply", keeping the `Ask coverage unknown` prefix that `relay.COVERAGE_MARK` matches.
- `src/superclaude/cli/sweep/models.py`: a defaulted "excluded" field on `TranscriptTail` and `SessionRow`; fix the comment at line 242.
- `src/superclaude/cli/asks/store.py`: `observe(..., excluded=frozenset())`; an unseen pending row of an excluded session closes with resolution `coverage_excluded` (never `reply_observed`); other rows unchanged; docstrings updated; existing positional callers keep working.
- `src/superclaude/cli/asks/relay.py`: read `ask_coverage.excluded_rows` defensively (missing or malformed gives an empty set, never an exception) and pass it to `observe` from `_scan`.
- `src/superclaude/core/WORKER-CONTRACT.md` (lines 150 and 157): one qualifying sentence naming excluded sessions and the `coverage_excluded` resolution. This line needs the owner's go before it is committed; the plan must keep it as a separate task that stops for that go.
- Tests in `tests/sweep/` and `tests/asks/` as listed under Acceptance.

## Acceptance

- A transcript whose tail holds the exact relay command as an assistant Bash tool_use is not coverage-unknown.
- A transcript whose command is `uv run --project … superclaude asks relay --send --run R` (not the exact form) stays coverage-unknown.
- A stale unjoined row is excluded; a fresh unjoined row stays unknown; a stale Orca-joined row stays unknown.
- An excluded session's unseen pending ask closes as `coverage_excluded`; a non-excluded unseen ask on a complete scan still closes as `reply_observed`.
- `check()` returns 1 when only excluded rows exist and nothing is pending.
- A no-Run pending row absent from a complete scan is closed and `check()` returns 1 in the same call.
- A malformed `ask_coverage` (missing key, wrong type) never raises in `relay.py`.
- `net.PROMPT` equals today's prompt text byte for byte.
- `tests/sweep/test_cli_contract.py` is updated for the new `excluded_rows` key; `tests/sweep/test_probes_allowlist.py` still passes unchanged; existing `observe` positional callers in `tests/asks/test_asks.py` keep working.
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/audit.log
- Hypothesis card (chosen diagnosis, calibrated 0.80): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/tier2-root-cause-analyst-hypothesis.md
- Merged fix design: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/impact/impact.md

## Pipeline Hardening
pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
```

### src/superclaude/cli/sweep/probes.py:931-948

```python
    readable = session_id is not None
    # Open asks (issue 980): read from the records already parsed above, no extra read.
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

### src/superclaude/cli/sweep/classify.py:1068-1091

```python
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
```

### src/superclaude/cli/sweep/report.py:899-919

```python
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

### src/superclaude/cli/asks/store.py:85-147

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

### src/superclaude/cli/asks/relay.py:63-73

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
```

### src/superclaude/cli/asks/relay.py:182-216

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

### src/superclaude/cli/asks/net.py:22-25

```python
PROMPT = (
    "Run: superclaude asks relay --send. Report its output. Change nothing else: never "
    "answer, type into, restart or close a worker."
)
```

### src/superclaude/cli/sweep/models.py:240-244

```python
    # Open asks found in the tail (issue 980); empty when none, and for every older caller.
    asks: tuple[AskEvidence, ...] = ()
    # True when the tail is cut and holds no assistant record, so an ask could be outside it:
    # "ask coverage unknown", never "no ask".
    ask_coverage_unknown: bool = False
```

## Coverage slice

| Requirement | Quote (verbatim, source.md) | Matched task | Method | Ratio |
|---|---|---|---|---|

| INF-001 (source.md:7) | skip the job's own sessions (exact command match) and unjoined transcripts idle past the 6 h sweep window, and close an excluded session's unseen question as `coverage_excluded`, never as answered. | Task 8 | containment | 0.68 |

| INF-002 (source.md:9) | The plan must follow it. | none | none | 0.0 |

| INF-003 (source.md:11) | the precheck exit rule (WORKER-CONTRACT.md:157, fail open) stays | Task 8 | containment | 0.7 |

| INF-004 (source.md:11) | `TRANSCRIPT_TAIL` (256 KiB) is not changed (issue 1142 hold) | none | none | 0.2857 |

| INF-005 (source.md:11) | Run discovery for unbound relay sessions stays with issue 1263 | none | none | 0.5 |

| INF-006 (source.md:11) | Orca-joined rows stay strict (never excluded as stale). | Task 4 | containment | 0.625 |

| INF-007 (source.md:11) | The installed Orca job's prompt text must stay byte-identical so the job needs no recreation. | none | none | 0.3333 |

| INF-008 (source.md:15) | `src/superclaude/cli/sweep/asks.py`: add the constant `RELAY_SEND = "superclaude asks relay --send"` | Task 2 | containment | 1.0 |

| INF-009 (source.md:15) | `is_relay_job(parsed)`, true only when an assistant Bash tool_use command, trimmed, equals `RELAY_SEND`. | Task 2 | containment | 0.9091 |

| INF-010 (source.md:16) | `src/superclaude/cli/asks/net.py`: build `PROMPT` from `RELAY_SEND`, text unchanged. | Task 2 | containment | 1.0 |

| INF-011 (source.md:17) | in `_tail_from_bytes` (line 947 today) add `and not is_relay_job(parsed)` to the `ask_coverage_unknown` expression | none | none | 0.4444 |

| INF-012 (source.md:17) | and mark the tail excluded. | Task 1 | containment | 0.6667 |

| INF-013 (source.md:18) | in `classify_all` (line 1090 today) add `and not stale` for unjoined rows only (Orca-joined rows handled at line 1057 stay strict) | Task 4 | containment | 0.6471 |

| INF-014 (source.md:18) | mark such a row excluded. | Task 6 | containment | 0.75 |

| INF-015 (source.md:19) | `_ask_coverage` emits `ask_coverage.excluded_rows` (sorted, sanitized like `unknown_rows`) | Task 5 | containment | 0.625 |

| INF-016 (source.md:19) | fix the "no assistant record" wording (lines 412 and 902 today) to say "no human reply", keeping the `Ask coverage unknown` prefix that `relay.COVERAGE_MARK` matches. | Task 5 | containment | 0.7895 |

| INF-017 (source.md:20) | a defaulted "excluded" field on `TranscriptTail` and `SessionRow` | Task 1 | containment | 1.0 |

| INF-018 (source.md:20) | fix the comment at line 242. | Task 1 | containment | 0.75 |

| INF-019 (source.md:21) | `src/superclaude/cli/asks/store.py`: `observe(..., excluded=frozenset())` | Task 6 | containment | 1.0 |

| INF-020 (source.md:21) | an unseen pending row of an excluded session closes with resolution `coverage_excluded` (never `reply_observed`) | Task 6 | containment | 0.9 |

| INF-021 (source.md:21) | other rows unchanged | Task 4 | containment | 0.6667 |

| INF-022 (source.md:21) | docstrings updated | none | none | 0.0 |

| INF-023 (source.md:21) | existing positional callers keep working. | none | none | 0.4 |

| INF-024 (source.md:22) | read `ask_coverage.excluded_rows` defensively (missing or malformed gives an empty set, never an exception) | none | none | 0.5455 |

| INF-025 (source.md:22) | pass it to `observe` from `_scan`. | Task 7 | containment | 1.0 |

| INF-026 (source.md:23) | one qualifying sentence naming excluded sessions and the `coverage_excluded` resolution. | Task 8 | containment | 0.625 |

| INF-027 (source.md:23) | This line needs the owner's go before it is committed; the plan must keep it as a separate task that stops for that go. | none | none | 0.4615 |

| INF-028 (source.md:24) | Tests in `tests/sweep/` and `tests/asks/` as listed under Acceptance. | Task 2 | containment | 0.8571 |

| INF-029 (source.md:28) | A transcript whose tail holds the exact relay command as an assistant Bash tool_use is not coverage-unknown. | Task 2 | containment | 0.6667 |

| INF-030 (source.md:29) | A transcript whose command is `uv run --project … superclaude asks relay --send --run R` (not the exact form) stays coverage-unknown. | Task 3 | containment | 0.7647 |

| INF-031 (source.md:30) | A stale unjoined row is excluded | Task 1 | containment | 1.0 |

| INF-032 (source.md:30) | a fresh unjoined row stays unknown | Task 4 | containment | 1.0 |

| INF-033 (source.md:30) | a stale Orca-joined row stays unknown. | Task 4 | containment | 1.0 |

| INF-034 (source.md:31) | An excluded session's unseen pending ask closes as `coverage_excluded` | Task 6 | containment | 1.0 |

| INF-035 (source.md:31) | a non-excluded unseen ask on a complete scan still closes as `reply_observed`. | Task 6 | containment | 0.8889 |

| INF-036 (source.md:32) | `check()` returns 1 when only excluded rows exist and nothing is pending. | Task 7 | containment | 0.6667 |

| INF-037 (source.md:33) | A no-Run pending row absent from a complete scan is closed and `check()` returns 1 in the same call. | Task 7 | containment | 0.9167 |

| INF-038 (source.md:34) | A malformed `ask_coverage` (missing key, wrong type) never raises in `relay.py`. | Task 7 | containment | 0.6 |

| INF-039 (source.md:35) | `net.PROMPT` equals today's prompt text byte for byte. | none | none | 0.5556 |

| INF-040 (source.md:36) | `tests/sweep/test_cli_contract.py` is updated for the new `excluded_rows` key | Task 5 | containment | 0.75 |

| INF-041 (source.md:36) | `tests/sweep/test_probes_allowlist.py` still passes unchanged | Task 3 | containment | 1.0 |

| INF-042 (source.md:36) | existing `observe` positional callers in `tests/asks/test_asks.py` keep working. | Task 6 | containment | 0.7 |

| INF-043 (source.md:37) | The change is limited to the files listed under Files | none | none | 0.2 |

| INF-044 (source.md:38) | No new lint or type errors introduced | none | none | 0.4 |

| INF-045 (source.md:51) | Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411. | none | none | 0.0909 |
