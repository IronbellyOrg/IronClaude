# Reflect Report (pre-execution): TASK-WF-remediationSourc-20261210-214456

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 97
citations_revalidated: 97
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md`
Spec: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md`
Code of record: origin/integration f4aa02101, exported read-only to `/tmp/integ-src` (this checkout is older; every code line below is an integration line unless marked).

## Verdict

FAIL as written: one blocking finding, and it is an owner decision, not a drafting error. Every reviewer judged the rest of the plan correct against the integration code.

- **F1 (blocking, Task 3 and the Constraints).** The spec promises the fix only for long-idle sessions "that Orca does not track" (source.md:3), but its strictness rule protects only rows the sweep's join code joined (source.md:11, :19). Orca's join key is the worker's terminal handle (`src/superclaude/cli/sweep/probes.py:579-581` here, :581 at integration), and a worker transcript whose tail is cut is never joined: it goes to `j.left` and stays an unjoined transcript row (`src/superclaude/cli/sweep/classify.py:768-777`). Every coverage-unknown row has a cut tail (probes.py:949), so Task 3's stale rule also excludes Orca workers idle past the window. On the live re-measure no Orca worker was joined at all (16 Orca rows, 387 transcripts noted "could not join", `/tmp/recheck/out/sweep-stdout.json`), so a guard on `joins.left` (option a) changes nothing live, and a guard on tab-map entries would keep `13857fc3` open. The owner must choose: (a) keep the guard for when the join works, knowing it does nothing today, or (b) accept that stale Orca workers are left out too and say so in the contract sentence.

Non-blocking but worth the owner's eye: F10 (exit 1 also needs the fix installed, Run resolution in the job's terminal, and no live session over 4 MiB without an owner message), F11 ("long-idle" means 6 hours, the default sweep window), F12 (the first complete scans will close unseen asks as "reply observed", including any that only scrolled out of the tail).

Run status: `success`. The evidence validator re-read all 97 citations (65 inferred-requirement quotes plus 32 others, including the live sweep counts) and dropped none (zero-drop flag recorded in audit.log); there are no grounding gaps. The FAIL above is the review's verdict on the plan, not a run failure. Open caveats: the merge debate's convergence was blocked by two high-severity invariant findings, which the merged card carries as F1 and F10 rather than resolving; one debate point stayed unresolved (S-005, whether a reviewer's table format was off-contract); one reviewer's model identity could not be verified.

## Tier decision

- Calibrated Tier 1 confidence 0.80 (`artifacts/t1-calibration.yaml`).
- `coverage_degraded: parsed-sparse` (65 inferred requirements, 0 labelled) blocks every Tier 1 stop; rule 4 fired (3 domains: code, tests, contract docs); rule 5 also held (`S_dev_density` 0.2462) (`artifacts/tier_decision.yaml`).
- Tier 2 engine: panel (`@wonsol`), 2 reviewers: t5a-1 Sonnet (analyzer), t5b-1 Haiku pin (qa); calibrated card scores 0.84 and 0.74; merged by `sc:adversarial` at standard depth: 25 of 26 debate points agreed, but convergence was BLOCKED by two high-severity invariant findings (INV-001, INV-009), which the merge carried into F1 and F10; base reviewer 1 (0.795 vs 0.639).
- `confidence_calibrated` 0.79 is the mean of the two calibrated Tier 2 cards.

## Coverage

- Labelled requirements (Pass 1): 0, so `coverage_pct` is null.
- Inferred requirements (Pass 2): 65; the automatic word-match put 49 on a task (`coverage_pct_union` 0.7538). Of the 16 unmatched rows, most are stated in the plan's Constraints or Goal in other words (INF-002, 006-010, 014, 017, 036, 062-065). The real gaps the reviewers found are the rollout limit (F9, source.md:13), the contract sentence not naming the accepted risk (F8), and the Task 1 test not checking the contract (F2).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | so that `superclaude asks relay --check` can exit 1 when long-idle sessions that Orca does not track are the only thing holding ask coverage open | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:3 | none (best Task 5, 0.4706) |
| INF-002 | on top of origin/integration (commit f4aa02101) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:3 | none (best Task 6, 0.4) |
| INF-003 | an unjoined transcript row whose last activity is older than the sweep window and whose tail is cut with no human reply is excluded from ask coverage instead of being "coverage unknown" | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:9 | Task 3 (containment 0.7) |
| INF-004 | the sweep reports such rows in `ask_coverage.excluded_rows` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:9 | Task 4 (containment 0.6667) |
| INF-005 | an excluded session's unseen pending ask is closed as `coverage_excluded`, never as an answer | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:9 | Task 5 (containment 0.7) |
| INF-006 | The relay-job exclusion of the first plan is dropped. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:9 | none (best Task 5, 0.3333) |
| INF-007 | its Amendment section governs the stale rule, and its relay-job parts no longer apply. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:9 | none (best Task 5, 0.3) |
| INF-008 | the work is done on a branch based on origin/integration (line numbers below are from that commit) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:11 | none (best Task 6, 0.2) |
| INF-009 | the precheck exit rule (WORKER-CONTRACT.md:157, fail open) stays | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:11 | none (best Task 1, 0.4) |
| INF-010 | `TRANSCRIPT_TAIL` stays as integration sets it (4 MiB) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:11 | none (best Task 3, 0.5) |
| INF-011 | Run discovery is not changed | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:11 | Task 6 (containment 1.0) |
| INF-012 | Orca-joined rows stay strict (never excluded as stale) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:11 | Task 3 (containment 0.75) |
| INF-013 | The owner's go on the contract sentence is asked for first: if it is refused, no code task runs. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:11 | Task 1 (containment 0.7273) |
| INF-014 | exit 1 also needs no live session without a human reply in its last 4 MiB, no unscanned transcript source and no undelivered ask; those still hold the gate by design. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:13 | none (best Task 5, 0.35) |
| INF-015 | one qualifying sentence each: ask coverage leaves out unjoined transcripts idle past the sweep window | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:17 | Task 1 (containment 0.9231) |
| INF-016 | such a session's unseen ask is closed as `coverage_excluded`, which means no longer tracked by the ask net, not settled and not a reply. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:17 | Task 1 (containment 0.8667) |
| INF-017 | Needs the owner's go, asked for before any code change. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:17 | none (best Task 1, 0.5) |
| INF-018 | a defaulted `ask_coverage_excluded: bool = False` field on `TranscriptTail` (field at :244) and `SessionRow` (field at :281) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:18 | Task 2 (containment 0.9091) |
| INF-019 | fix the comment at :242-243 to say "no human reply" | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:18 | Task 2 (containment 1.0) |
| INF-020 | set `ask_coverage_unknown=tail.ask_coverage_unknown and not stale` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:19 | Task 3 (containment 1.0) |
| INF-021 | `ask_coverage_excluded=tail.ask_coverage_unknown and stale` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:19 | Task 2 (containment 1.0) |
| INF-022 | Orca-joined rows (:1056-1059) stay strict. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:19 | Task 3 (containment 0.7143) |
| INF-023 | `_ask_coverage` (:899-919) emits `excluded_rows` (sorted, sanitized like `unknown_rows`) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:20 | Task 4 (containment 0.7778) |
| INF-024 | `complete` unchanged | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:20 | Task 1 (containment 1.0) |
| INF-025 | fix the "no assistant record" wording at :412, in the `_ask_coverage` docstring (:900-906) and in the module docstring (:23-26) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:20 | Task 4 (containment 0.9231) |
| INF-026 | keeping the `Ask coverage unknown` prefix that `relay.COVERAGE_MARK` matches | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:20 | Task 4 (containment 1.0) |
| INF-027 | `observe(..., excluded=frozenset())` keyword | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:21 | Task 5 (containment 1.0) |
| INF-028 | an unseen, in-scope, pending row that matches `excluded` (its `row_id` is in the set, or its `ask_id` is `ask1:<sid>:...` and `transcript:<sid>` is in the set) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:21 | Task 5 (containment 1.0) |
| INF-029 | closes with resolution `coverage_excluded` (never `reply_observed`) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:21 | Task 5 (containment 0.8) |
| INF-030 | other rows unchanged | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:21 | Task 1 (containment 0.6667) |
| INF-031 | module and function docstrings name the new resolution | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:21 | Task 5 (containment 0.8333) |
| INF-032 | `_scan` (:308-323) reads `ask_coverage.excluded_rows` defensively (missing, non-dict `ask_coverage` or non-list value gives an empty set, never an exception) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:22 | Task 6 (containment 0.6316) |
| INF-033 | and passes it to `store.observe` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:22 | Task 5 (containment 1.0) |
| INF-034 | Tests: `tests/sweep/test_classify.py`, `tests/sweep/test_report.py`, `tests/sweep/test_cli_contract.py`, `tests/asks/test_asks.py`. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:23 | Task 1 (containment 0.8235) |
| INF-035 | The owner's go on the contract sentence is recorded (time and words) before any code task | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:27 | Task 1 (containment 0.8182) |
| INF-036 | without it the work stops. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:27 | none (best None, 0.0) |
| INF-037 | A stale unjoined row with an unknown tail is excluded and not unknown, with or without a tab-map entry for its session | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:28 | Task 3 (containment 1.0) |
| INF-038 | a fresh unjoined row stays unknown | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:28 | Task 3 (containment 1.0) |
| INF-039 | a stale Orca-joined row stays unknown | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:28 | Task 3 (containment 1.0) |
| INF-040 | Tests build tails with `dataclasses.replace` or direct `TranscriptTail(...)` construction and unjoined rows with `tab_map=()` and with `tab_map=(entry(sid),)` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:28 | Task 3 (containment 0.9286) |
| INF-041 | `_ask_coverage` with one excluded row and no unknown rows gives `complete: True` and that row id in `excluded_rows` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:29 | Task 4 (containment 1.0) |
| INF-042 | ids pass through `sanitize` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:29 | Task 4 (containment 1.0) |
| INF-043 | The three exact-dict tests in `tests/sweep/test_report.py` (:770-774, :783-787, :797-801) gain `"excluded_rows": []` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:30 | Task 4 (containment 0.9375) |
| INF-044 | `tests/sweep/test_cli_contract.py` (:1051-1055) gains `"excluded_rows": [str]` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:30 | Task 4 (containment 0.8889) |
| INF-045 | the report text still starts its coverage line with `Ask coverage unknown` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:30 | Task 4 (containment 0.7778) |
| INF-046 | `observe(..., coverage_complete=True, excluded={"transcript:S9"})` closes the unseen pending `ask1:S9:...` row as `coverage_excluded` and `pending_relays` no longer lists it | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:31 | Task 5 (containment 1.0) |
| INF-047 | on the same scan another session's unseen pending row closes as `reply_observed` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:31 | Task 5 (containment 1.0) |
| INF-048 | a row stored with `row_id` `orca:D1` and `ask_id` `ask1:S9:...` is matched through the session | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:31 | Task 5 (containment 1.0) |
| INF-049 | with `coverage_complete=False` nothing closes | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:31 | Task 5 (containment 1.0) |
| INF-050 | a `coverage_excluded` row seen again is pending again | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:31 | Task 5 (containment 1.0) |
| INF-051 | The plan states the assumption that a transcript's file name equals its last record's `sessionId`. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:31 | Task 5 (containment 0.75) |
| INF-052 | `check()` returns 1 when the payload's `ask_coverage` is complete with only excluded rows and nothing pending | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:32 | Task 6 (containment 0.9167) |
| INF-053 | the pending S9 row in that test is stored with `run_id` None or the payload carries a single Run in `scope.runs` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:32 | Task 6 (containment 0.7692) |
| INF-054 | a no-Run pending row absent from a complete scan is closed and `check()` returns 1 in the same call | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:32 | Task 6 (containment 1.0) |
| INF-055 | a missing, None, string or non-dict `ask_coverage`/`excluded_rows` never raises and behaves like an empty set | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:32 | Task 6 (containment 0.7692) |
| INF-056 | Existing positional `observe` callers keep working (tests/asks/test_asks.py and tests/paid/test_terminal_asks_real.py). | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:33 | Task 5 (containment 0.7857) |
| INF-057 | Closing check: `git diff --name-only` against the base lists only the files above | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:34 | Task 6 (containment 0.6667) |
| INF-058 | `uv run pytest tests/sweep tests/asks -q` and `uv run ruff check src/superclaude/cli/sweep src/superclaude/cli/asks` pass | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:34 | Task 6 (containment 1.0) |
| INF-059 | the project's type check runs on the changed modules if one is configured | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:34 | Task 6 (containment 1.0) |
| INF-060 | the search for code that enumerates ask resolutions is recorded | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:34 | none (best Task 5, 0.5) |
| INF-061 | No new lint or type errors introduced. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:35 | none (best Task 6, 0.4) |
| INF-062 | Drop the relay-job exclusion (RELAY_SEND, is_relay_job, net.py, probes.py) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:39 | none (best Task 5, 0.4) |
| INF-063 | Constraints allow the named tests under tests/sweep/ and tests/asks/ (review F11). | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:39 | none (best Task 6, 0.5) |
| INF-064 | Malformed excluded_rows reads as an empty set; switching to "unknown coverage" is a later owner decision (review F13). | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:39 | none (best Task 1, 0.3077) |
| INF-065 | Downstream stages must not re-green a blocked/advisory closure | .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md:54 | none (best None, 0.0) |

## Findings (merged Tier 2 card)

Pre-execution review: the post-execution deviation classes do not apply, so each finding carries its review grade.

### Deviation D-F1: the stale rule reaches Orca workers, and no join-based guard stops it live
- **Location:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md:21, :29, :54-57
- **Mapped tasklist item:** Task 3 (and the Constraints line, and the Task 1 sentence)
- **Spec section:** source.md:3 vs source.md:11 and :19 (INF-001, INF-012, INF-022, INF-039)
- **Evidence:** src/superclaude/cli/sweep/probes.py:579-581 (join key `assigneeHandle`); src/superclaude/cli/sweep/classify.py:768-777 (cut tail goes to `j.left`, never joined); /tmp/integ-src/src/superclaude/cli/sweep/classify.py:1056-1059 (an Orca row with no joined tail gets `ask_coverage_unknown=False`) and :917-924 (the "could not join" and "not in scoped Runs" notes); live: 16 Orca rows with no join note, 387 transcripts "could not join", `13857fc3` has a tab-map entry
- **Classification:** Blocking (Decision)
- **Classification rationale:** both reviewers and both debate advocates agree the rule reaches Orca workers; the invariant probe showed option (a) is vacuous on live data; the choice between (a) and (b) is a scope decision only the owner can make
- **Default remediation:** none without the owner's choice. Under (a): Task 3 excludes only when `stale and idx not in joins.left`, adds a path-B test, and the Goal says the guard is inactive while the join does not work. Under (b): drop "Orca-joined rows are never excluded as stale" from the Constraints and Task 3, make the planned Orca test assert a stale cut-tail Orca worker is excluded, and widen the Task 1 sentence to say Orca workers idle past the window are left out too.

### Non-blocking findings

| ID | Grade | Task | Finding | Evidence |
|---|---|---|---|---|
| F2 | Medium | 1, 6 | Task 1's test command runs two files that only name the contract in comments; the real wording pins are in tests/skills/ and none of the closing checks run them | plan:34; tests/skills/test_worker_contract.py:289-316 |
| F10 | Medium | Goal | Exit 1 on live data also needs the fix installed for the check and its child sweep, Run resolution in the job's own terminal, and no live session over 4 MiB without an owner message; name these or add a post-release live check | plan:15; source.md:3, :13 |
| F11 | Medium | Goal, 1 | "Long-idle" means older than the sweep window, 6 h by default, and the relay passes no window; state 6 h in the contract sentence and pin the default in a test | src/superclaude/cli/sweep/commands.py:39; plan:15, :29, :54 |
| F12 | Medium | 5 | The first complete scans let the existing rule close every unseen in-scope ask as `reply_observed`, including asks that only scrolled out of the tail; tell the owner before rollout | src/superclaude/cli/asks/store.py:135-145; plan:78, :81 |
| F3 | Note | Constraints | "Stays word for word" vs appending a sentence to the :157 bullet | plan:21, :29-33 |
| F4 | Note | 4 | The single-line Grep misses "no assistant record" wrapped across report.py:24-25 | src/superclaude/cli/sweep/report.py:23-26 |
| F5 | Note | 6 | For a non-dict `ask_coverage`, `check()` returns 0, not 1; assert `excluded_rows(...) == frozenset()` and `check() == 0` | src/superclaude/cli/asks/relay.py:77-80; plan:93 |
| F6 | Note | 2 | `TranscriptTail.ask_coverage_excluded` is never set; say it is reserved | plan:42; src/superclaude/cli/sweep/probes.py:947-949 |
| F7 | Note | 5 | The resolution-consumer Grep also hits unrelated modules; record them as unrelated | plan:83 |
| F8 | Note | 1 | The contract sentence does not name the accepted risk the Amendment says it names | plan:29; .dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md:63 |
| F9 | Note | Goal | The Goal omits the rollout limit (release plus Coder template update) | source.md:13; plan:15 |

Full merged card: `adversarial/merged-output.md`; debate: `adversarial/adversarial/debate-transcript.md`; invariant probe: `adversarial/adversarial/invariant-probe.md`.

## Telemetry worth knowing

- Reviewer t5b-1 (Haiku pin) could not state its model ("identifier unavailable"); identity unverified, not contradicted (`panel/notes.md`).
- Executor, calibrators and the debate judge share the opus class (calibrator_diversity degraded; judge collides with the executor, not the reviewers).
- Vendor diversity single (all Anthropic gateway aliases), warn-only.
- Side discovery (not part of this plan): on live data the sweep joins no Orca worker to its transcript at all (INV-001); the cause (handle vs tab-map key mismatch, or missing tab files) was not investigated.

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: 3 / 97 = 0.03

[INFERRED] Whether ask `5aea13b8` was answered or only scrolled out of the 4 MiB tail (F12) is not shown.
[INFERRED] Why the live join matched none of the 16 Orca workers is not investigated.
[INFERRED] How often a transcript's file name differs from its last record's session id is unmeasured (plan states the assumption).

## Recommendations

### Recommendation R-001: Get the owner's choice on F1, then revise Task 3, the Constraints and the Task 1 sentence
- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md (Constraints, Task 1, Task 3)
- **Change:** as in D-F1's default remediation for the chosen option.
- **Verifier:** re-read the three places; after implementation the new classify test matches the chosen option.
- **Linked deviation(s):** D-F1
- **Priority:** P0

### Recommendation R-002: Fix the Task 1 test command
- **File:** same plan (Task 1, Task 6)
- **Change:** run tests/skills/test_worker_contract.py, tests/skills/test_coordinator_startup_contract.py, tests/skills/test_confirmation_channels.py and tests/issue_pipeline/test_brief.py in Task 1 and in the closing check.
- **Verifier:** re-read Task 1 and Task 6.
- **Linked deviation(s):** none (F2)
- **Priority:** P1

### Recommendation R-003: State the Goal's limits and the 6-hour window
- **File:** same plan (Goal, Task 1)
- **Change:** name the rollout limit and the live gates (F9, F10), say "long-idle" means 6 h and pin the default (F11), and tell the owner about the first-scan closings (F12).
- **Verifier:** re-read the Goal and Task 1.
- **Linked deviation(s):** none (F9-F12)
- **Priority:** P1

### Recommendation R-004: Tighten the small test and wording items
- **File:** same plan (Constraints, Tasks 2, 4, 5, 6)
- **Change:** F3 scope the "word for word" line; F4 multiline Grep; F5 exact assertions; F6 say the field is reserved; F7 record unrelated hits; F8 name the accepted risk in the sentence.
- **Verifier:** re-read the tasks.
- **Linked deviation(s):** none
- **Priority:** P2
