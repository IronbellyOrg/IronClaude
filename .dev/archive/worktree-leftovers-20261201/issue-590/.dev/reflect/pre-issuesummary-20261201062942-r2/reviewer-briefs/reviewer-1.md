## T1 card excerpt

# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
Author: orchestrator session (sonnet slot, claude-gw-tier1b), codegraph fresh, Grep/Read confirmed.

## Root cause and deviation findings (analyzer slice)

Grading follows the output-style rule: Blocking only for Decision, Missing or Safety consequences; Medium is a real weakness nothing named rests on; Note is form only.

- F1 Medium: Task 6 runs `uv run superclaude sweep run` with no `--run` and no `--root`. `sweep run` takes the Run bound to the terminal, else the Run ledger, else exits 2 (src/superclaude/cli/sweep/commands.py:268-280), and takes the checkout root from the current folder (commands.py:235-239), so run from this worktree it scans this worktree, not the Coordinator checkout that produced the baseline report. Task 6's own acceptance asks for a matched baseline comparison, which it cannot get without `--run run_93bfa00cae2b --root /home/coder/workspaces/IronClaude` (the report must land under `<root>/.dev/sweeps/`, commands.py:240-244). The Task 6 blocked path keeps this from being a false claim.
- F2 Medium: Task 3 says to add an assertion "in the existing JSON test" of tests/sweep/test_cli_contract.py. [INFERRED] No test there was found that builds a settled worker without a contract: the note literal appears only in src/superclaude/cli/sweep/classify.py:87 and tests/sweep/test_classify.py:94. The instruction cannot be followed as written; a new test is needed.
- F3 Medium: Task 4 edits src/superclaude/commands/sweep.md but its acceptance criteria do not run tests/commands/test_sweep_command.py, which pins that file: no `src/superclaude/` path (test_sweep_command.py:162-164) and two sentences that must stay before `## Triggers` (test_sweep_command.py:523-532). The planned edit (line 14, before `## Triggers`) stays safe only if those sentences are kept.
- F4 Medium: Task 2 does not say what the original "Could not determine" table shows when every unknown row carries the note. `_could_not_determine` prints NO_RECORDS only when there are no rows at all (src/superclaude/cli/sweep/report.py:331-333).
- F5 Medium: the source says to validate against the default-branch fixes (source.md:34); no task or acceptance line states that baseline. HEAD equals origin/integration (2eba2d81f), recorded only in the grounding artifact.
- F6 Medium: Task 1 records the wording choice (separate group, not a ninth class) as unresolved for the owner, but Tasks 2 to 4 depend only on Task 1 existing, not on the owner confirming. A "ninth class" answer would redo Tasks 2 to 4.
- F7 Note: tests/sweep/test_report.py:545 and :914 compare `headings_of(text)` with HEADINGS. The new `###` heading prints only when a row carries the note, and no fixture there uses the note, so they stay green.
- F8 Note: codegraph_callers finds no callers of `_could_not_determine`; it is referenced (not called) in the SECTIONS tuple at report.py:547. An empty graph answer is not "no callers".
- F9 Note: the note is set for every settled row without a contract (`_settled`, classify.py:114; `_rule_fallback`, classify.py:342), including Orca outcomes partial and failed (tests/sweep/test_classify.py:652-654). "Settled workers" is the accurate heading; the source calls them "finished workers".


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T06:29:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-590 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-590

### .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md:1-92

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261201-052035
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Sweep issue 590: show settled workers with no contract read as their own group, document the bounds, record live counts

Source: ./source.md
Goal: A sweep on a large Run shows every worker it could not read a contract for in a clearly labelled group of its own (not mixed into the general could-not-determine rows), the read bounds are documented without obsolete numbers, and the before/after counts are recorded.

## Constraints

- Scope is the sweep subsystem only (`src/superclaude/cli/sweep/`, `tests/sweep/`, the sweep command and skill text). Do not build contract storage or retention; that is open issue 954.
- Do not reimplement the delivered fixes of PRs 937, 945 and 948 (paged worker list, demand-sized reads, relative contract paths, removed-worktree reason). Reuse their tests.
- Keep the eight class names in `src/superclaude/cli/sweep/models.py` (`CLASSES`) and the JSON `summary` key set unchanged: `tests/sweep/test_cli_contract.py` pins both exactly. A settled worker without a parsed contract stays classed "could not determine" and is never reported as finished.
- The sweep stays read-only. Keep the five-minute minimum between coordinator sweeps and no cleanup or retry from a label (WC-16).
- Accepted limitations FIN-F7 and D-01 on parent issue 534 and the 194 contracts accepted as lost on issue 766 stay out of scope.
- Edit `src/superclaude/` sources only, then run `make sync-dev`; never stage `.claude/` mirrors. Primitive text names installed paths, not `src/superclaude/...`.

## Phase 1: Reconcile the issue with delivered work

## Task 1: Write the scope reconciliation record

Create `./artifacts/scope-reconciliation.md` in this package. For each "Done when" item of issue 590 (read workers beyond 50 or explain every skip; show settled workers with no read contract separately; regression checks; before/after live counts) give one row: delivered by PR 937, 945 or 948 with the test that pins it (for example `tests/sweep/test_probes_allowlist.py` 101 and 250 worker paging, threaded equality, show-cap reason, removed-worktree reason), or remaining and owned by Task 2 to Task 6. Record the one open decision: the unread-result wording is shown as a separate group inside "could not determine" (this plan's choice) rather than as a ninth class, because a ninth class would change `CLASSES` and the pinned JSON contract; state this as UNRESOLVED for the owner to confirm and name issue 954 as not folded in.

Acceptance criteria:
- `./artifacts/scope-reconciliation.md` exists and has one row per Done-when item, each naming either a PR number plus a test file or one of Task 2 to Task 6.
- The file contains a line starting `Decision (unresolved, owner to confirm):` that names the separate group choice and the ninth-class alternative.

## Phase 2: Show unread-result workers as their own group

## Task 2: Split the "Could not determine" section into two tables

Depends on: Task 1

In `src/superclaude/cli/sweep/report.py`, change `_could_not_determine` (the only caller is the `SECTIONS` tuple) so rows whose `classification.notes` contain the missing-contract note are printed in a second table under the heading `### Settled workers with no contract read (N)`, with a one-line plain explanation that the worker has settled in Orca but no parsed contract was read, so it is not counted as finished and nothing is implied about safe closure. Match the note with a local literal in `report.py` next to `COULD_NOT_JOIN` (`report.py:40`), the same pattern that file already uses; the value must equal `NOTE_NO_CONTRACT` in `src/superclaude/cli/sweep/classify.py:87`. All other unknown rows stay in the first table, and the existing distinct-id line at the end covers both tables. Do not change `classify.py`, `models.py`, `to_json` or the JSON `summary` keys.

Acceptance criteria:
- A report with one unknown row carrying the missing-contract note and one without prints the first row only under the new `### Settled workers with no contract read` heading and the second only in the original table; a report with no such row prints no new heading.
- `shift brief` and the counts of the `could not determine` class are unchanged (the group is a subset of that class).
- `render` output for a result with no missing-contract rows is byte-identical to before for the `## Could not determine` section, so `tests/sweep/test_report.py::test_sp16_literal_is_printed_under_could_not_determine` still passes unchanged.

## Task 3: Add regression tests for the grouping and the literal

Depends on: Task 2

In `tests/sweep/test_report.py` add three tests next to `test_sp16_literal_is_printed_under_could_not_determine` (line 1272), using its `crow`, `result_of`, `block` and `tables` helpers: (a) a row with the missing-contract note appears under the new heading and not in the first table, and a row without it does the opposite; (b) no heading is printed when no row has the note; (c) the local literal in `report.py` equals `NOTE_NO_CONTRACT` imported from `superclaude.cli.sweep.classify`. In `tests/sweep/test_cli_contract.py` keep the exact JSON key spec at lines 960-967 untouched and add an assertion in the existing JSON test that the missing-contract row keeps `class` equal to `could not determine` and its `notes` list holds the note, so the JSON stays the machine-readable source of the group.

Acceptance criteria:
- `uv run pytest tests/sweep/test_report.py tests/sweep/test_cli_contract.py tests/sweep/test_classify.py -v` passes, including the three new tests.
- Breaking the literal in `report.py` makes test (c) fail, and removing the second table makes test (a) fail.
- `tests/sweep/test_classify.py` tests at lines 645-673 (`N_NO_CONTRACT` note only on a settled row without a contract) pass unchanged.

## Task 4: Describe the group in the sweep command text

Depends on: Task 2

In `src/superclaude/commands/sweep.md`, add one sentence at the line-14 description of what the report contains (the `could not determine` class is named there): workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside "could not determine", and they are never treated as finished or as safe to close. `src/superclaude/skills/sc-sweep-protocol/SKILL.md` only prints the counts and the report path and does not describe the classes, so it is not edited. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `src/superclaude/commands/sweep.md` contains the heading text `Settled workers with no contract read` exactly once and no `src/superclaude/` path.
- `make verify-sync` exits 0 and `git status --short` shows no staged `.claude/` path.

## Phase 3: Document the read bounds

## Task 5: Replace the obsolete show-cap wording and state the bounds in one place

In `src/superclaude/cli/sweep/probes.py` rewrite the `_orca_reads` docstring (lines 1314-1318), which still says `min(D, 50)`, to describe the current rule: the default `Budget(shows=None)` sizes the detail reads from worker demand, so only the 90-second time budget bounds them, and an explicit integer cap is split across Runs. Extend the comment block above `WORKER_LIST_PAGE` (lines 108-112) with the single list of bounds: page size 100, at most 50 pages, five threads, 90-second total, 10-second per call, and that every skipped read is recorded as an unscanned source with its reason. Change comments only; no behavior change.

Acceptance criteria:
- `grep -n "min(D, 50)" src/superclaude/cli/sweep/probes.py` prints nothing.
- The bounds comment names `WORKER_LIST_PAGE`, `WORKER_LIST_MAX_PAGES`, `SHOW_THREADS` and the 90- and 10-second budget values that `Budget.__init__` (`probes.py:160-169`) actually uses.
- `uv run pytest tests/sweep/test_probes_allowlist.py -v` passes unchanged, including the default-versus-explicit-cap test near line 1224 and the 101 and 250 worker paging tests.

## Phase 4: Record the live before and after counts

## Task 6: Run one read-only live sweep and write the comparison

Depends on: Task 2, Task 5

With the owner's authorization for a live read-only sweep, run `uv run superclaude sweep run` against a current large Run (the original Run `run_93bfa00cae2b` if Orca still lists it, otherwise the largest available Run) and write `./artifacts/live-comparison.md`. Table the baseline from `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md` (264 rows: 1 waiting, 263 could not determine, 50 skipped worker reads, 45 read workers with no contract, 5 working-rule matches overridden, 163 transcript rows) against the new run: counts per class, the size of the new "Settled workers with no contract read" group, the number of cap-skipped or time-budget-skipped reads and their reasons, and the elapsed time. State which Run was used and, if it is not the original, that the comparison is not matched. If no live Run is reachable or the owner has not authorized it, write the file with outcome `blocked` and the reason; do not substitute invented numbers.

Acceptance criteria:
- `./artifacts/live-comparison.md` exists with a baseline column and a new-run column for each count above, or a single `blocked:` line with the reason.
- The file names the Run id, the sweep report path and the date, and says whether the Run is the original.
- No file outside this package and the sweep report directory was written by the live run, and no worktree or terminal was closed.

```

### src/superclaude/cli/sweep/classify.py:84-90

```python
NOTE_TRANSCRIPT_UNREADABLE = "unscanned: transcript not readable"
NOTE_CONTRACT_UNREADABLE = "unscanned: contract not readable"
NOTE_PARTIAL = "partial: usable not yet judged"
NOTE_NO_CONTRACT = "no contract read for this row; finished needs a parsed contract"
REASON_WORKTREE_UNREADABLE = "unscanned: worktree not readable"
REASON_NOT_OBSERVABLE = (
    "report read, open PR and unmerged commits not observable"  # SPEC section 7
```

### src/superclaude/cli/sweep/classify.py:114-115

```python
def _settled(orca: OrcaObservation | None) -> bool:
    return orca is not None and orca.outcome in _SETTLED_OUTCOMES
```

### src/superclaude/cli/sweep/classify.py:331-343

```python
def _rule_fallback(row: SessionRow, ctx: SweepContext) -> Classification:
    orca = row.orca
    if orca is None:
        seen = "no Orca row"
    else:
        seen = (
            f"liveness_verdict {orca.liveness_verdict}, outcome {orca.outcome}, "
            f"status {orca.status}"
        )
    evidence = f"no rule 1 to 8 matched ({seen}; person_started {row.person_started})"
    # An Orca row that is settled but not finished lacks a contract (rule 6 needs one).
    notes = (NOTE_NO_CONTRACT,) if _settled(orca) and row.contract is None else ()
    return _classification(C_UNKNOWN, "fallback", evidence, notes=notes)
```

### src/superclaude/cli/sweep/report.py:328-351

```python
def _could_not_determine(result: SweepResult, ctx: SweepContext) -> str:
    rows = sorted(_rows(result, _UNKNOWN), key=lambda r: r.row.row_id)
    out = ["## Could not determine", ""]
    if not rows:
        out.append(NO_RECORDS)
        return "\n".join(out)
    out.append(
        _table(
            ("ID", "Rule", "Evidence", "Notes"),
            [
                (
                    r.row.row_id,
                    r.classification.rule,
                    r.classification.evidence,
                    "; ".join(r.classification.notes),
                )
                for r in rows
            ],
        )
    )
    if any(COULD_NOT_JOIN in r.classification.notes for r in rows):
        out += ["", COULD_NOT_JOIN]
    out += ["", _distinct(r.row.row_id for r in rows)]
    return "\n".join(out)
```

### src/superclaude/cli/sweep/commands.py:229-244

```python
@click.option(
    "--window",
    default=DEFAULT_WINDOW,
    show_default=True,
    help="Activity window: <N>h or <N>d, at most 720h or 30d.",
)
@click.option(
    "--root",
    default=None,
    help="Checkout root. Default: found from the current folder.",
)
@click.option(
    "--output",
    default=None,
    help="Report folder, <root>/.dev/sweeps/ or below. Default: <root>/.dev/sweeps/.",
)
```

### src/superclaude/cli/sweep/commands.py:266-282

```python
        budget = probes.Budget()
        run_source = None
        if not runs:
            stage = "bind"
            try:
                runs = (probes.bind_run(budget),)
            except probes.BindingError as exc:
                # No --run and no bound Run: take the Run ids from the Run ledger (no Orca call).
                data = ledger.read_ledger(ledger.ledger_path(None))
                if data is None:
                    raise probes.BindingError(
                        f'{exc} run "superclaude sweep ledger" first'
                    ) from None
                runs = tuple(entry["id"] for entry in data["runs"])
                run_source = ledger.source_line(data, now)
        ctx = SweepContext(now, span, now - span, checkout, runs, run_source)
        stage = "collect"
```

### tests/sweep/test_cli_contract.py:958-967

```python
    "worktrees": [_WORKTREE],
    "waiting": {"a": [str], "b": [str]},
    "summary": {
        "counts": {name: int for name in CLASSES},
        "bound_reached": int,
        "visible": int,
        "historical": int,
        "total": int,
        "total_is_lower_bound": bool,
    },
```

### tests/commands/test_sweep_command.py:523-532

```python
def test_sweep_command_says_report_columns_are_observations_not_advice():
    assert _REPORT_FACTS_SENTENCE in _text(_COMMAND).split("## Triggers", 1)[0]


def test_sweep_skill_boundaries_say_report_columns_are_observations_not_advice():
    assert _REPORT_FACTS_SENTENCE in _section(_text(_SKILL), "## Boundaries")


def test_sweep_command_says_phase1_stalled_and_fenced_zero_means_nothing():
    assert _PHASE1_SENTENCE in _text(_COMMAND).split("## Triggers", 1)[0]
```

### src/superclaude/cli/sweep/probes.py:1314-1318

```python
    """worker-list and task-list (ready and all) for every Run, then worker-show.

    The shows start only after every ``worker-list`` is read, so the show cap is split by
    the rows each Run really has (DESIGN 7.1: ``min(D, 50)``).
    """
```

### src/superclaude/cli/sweep/probes.py:108-112

```python
WORKER_LIST_PAGE = 100  # page size from the 1.0a capture; also the largest ``--limit``
WORKER_LIST_MAX_PAGES = 50  # same page cap as the Run-list builder (ledger.py)
# Threads that read the ``worker-show`` replies (issue 766 measured 4.6 times faster at five
# threads with identical answers; a measurement, not a guarantee). 1 reads them one by one.
SHOW_THREADS = 5
```

## Coverage slice

| Requirement | Source line | Best task | Ratio | Method |
|---|---|---|---|---|
| INF-001: read workers beyond the old 50-detail limit or explain every skip | 11 | Task 1 | 0.7 | containment |
| INF-002: handle finished workers whose contracts were not read without hiding t | 11 | Task 2 | 0.6 | containment |
| INF-003: add regression checks | 11 | Task 1 | 0.667 | containment |
| INF-004: record before/after live counts | 11 | Task 1 | 1.0 | containment |
| INF-005: the separate wording requirement needs an explicit decision rather tha | 11 | Task 1 | 0.6 | containment |
| INF-006: open #954 covers preserving future contracts and must not be silently  | 11 | Task 1 | 0.444 | none |
| INF-007: Validate or implement against the default-branch fixes, not the stale  | 34 | Task 3 | 0.222 | none |
| INF-008: retain the five-minute minimum and no autonomous cleanup or retry from | 28 | Task 5 | 0.125 | none |
| INF-009: Any retained unread-result wording must be consistent across outputs w | 22 | Task 2 | 0.333 | none |

