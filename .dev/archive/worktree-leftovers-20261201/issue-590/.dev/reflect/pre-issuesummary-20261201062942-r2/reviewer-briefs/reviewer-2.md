## T1 card excerpt

## Coverage and acceptance (qa slice)

Pass 1 (ID regex): 0 labeled ids. Pass 2: 18 inferred rows, every quote verified verbatim on its cited source.md line by script (bad rows: []).
Deterministic containment (>= 0.6, single task item, Constraints not counted as a task item): matched 7 of 18; coverage_pct_union = 0.3889; S_dev_density = 0.6111. Unmapped: INF-006, INF-007, INF-008, INF-009, INF-010, INF-012, INF-014, INF-015, INF-016, INF-017, INF-018.
[INFERRED] Manual read: INF-006, 008, 010, 012, 016, 018 are scope limits (do-not rules) that the plan states under `## Constraints` (constraints word overlap 0.44, 0.75, 0.78, 0, 0.33, 0.17); the strict matcher cannot see them, so the union number understates coverage. INF-007, 009, 014, 015, 017 are weaker: see F5 for INF-007; INF-009 is carried by the Task 2 explanation line; INF-017 (authorized live comparison) is in Task 6.
Acceptance criteria quality: Tasks 1, 2, 3, 5 have observable, checkable criteria; Task 4 lacks the sweep command test (F3); Task 6 lacks the command line (F1).

## Risk register

- Regression candidates: none found; the plan changes report.py text only and keeps CLASSES and the JSON summary key set (tests/sweep/test_cli_contract.py:960-967).
- Blast radius: `NOTE_NO_CONTRACT` reaches only `_rule_fallback` (codegraph_impact); `_could_not_determine` is reached through SECTIONS only.
- Untested invariant: a literal duplicated between classify.py:87 and report.py (Task 3 test (c) covers it).

## Recommendation

Proceed after one-line additions for F1 and F3 (command with --run and --root; add tests/commands/test_sweep_command.py to Task 4 acceptance); F2, F4, F5, F6 are follow-ups.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T06:29:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-590 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-590

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:1-39

```markdown
# Summary: #590 Sweep: first live run classified 1 of 264 sessions (show cap of 50, finished workers need an unread contract)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/590
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; remaining work is in the sweep subsystem, over 4 and up to 16 hours)
- Effort estimate: 8 hours
- spec-route: design — Medium issue with explicit “Done when” criteria; the design must reconcile the remaining unread-result wording and acceptance evidence with already merged fixes.

## What the issue asks for

Make the sweep useful on large Runs: read workers beyond the old 50-detail limit or explain every skip, handle finished workers whose contracts were not read without hiding them in the general unknown group, add regression checks, and record before/after live counts. The issue is out of date against `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237`: PR #937 already adds bounded paging, demand-sized detail reads and parallel collection, while PRs #945/#948 improve contract discovery and explain removed-worktree losses. Ordinary settled workers without parsed contracts still remain “could not determine”, so the separate wording requirement needs an explicit decision rather than an assumption that the issue is done. This check measured the original 263 unknown rows as 50 skipped worker reads, 45 read workers missing contracts, five working-rule matches overridden by tail-only uncertainty, and 163 transcript rows; zero final working labels did not mean no worker looked live. Later live evidence on a different Run is recorded under closed #766, whose owner accepted 194 lost contracts; open #954 covers preserving future contracts and must not be silently folded into this issue.

Remaining-work estimate: 1 hour to reconcile #590 with delivered fixes and related decisions, 3 hours for the unread-result wording and focused tests if retained, 2 hours for bounds/acceptance documentation, and 2 hours for an authorized live comparison and evidence review. Assumption: #590 remains a bounded sweep-only follow-up, not a new contract-storage implementation; expanding it into #954 requires a new estimate and scope review. A matched new live run for #590's original Run is Not known yet. No tests or live sweep were run by this worker.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/sweep/probes.py` | Collects pages, budgets detail reads, records skipped sources and reads contracts. Default shows are now sized from worker demand; five threads, a 90-second budget and 50-page bound remain. One docstring still quotes the obsolete fixed cap. |
| `src/superclaude/cli/sweep/models.py` | Shared relative contract-path rules, fixed class names, and observation/source records. No separate completed-but-unread class currently exists. |
| `src/superclaude/cli/sweep/classify.py` | Matches contracts to workers and assigns labels. Normal finished results require a parsed contract; missing contracts retain the unknown fallback. Tail-only uncertainty no longer overrides a proved finished match, but still affects other cases. |
| `src/superclaude/cli/sweep/report.py` | Renders text and JSON, per-source reasons and incomplete-list warnings. Any retained unread-result wording must be consistent across outputs without implying admission or safe closure. |
| `src/superclaude/cli/sweep/commands.py` | Validates `sweep run`, creates the default budget and publishes the report. Explicit `--run` bypasses the newer ledger fallback. |
| `src/superclaude/cli/sweep/ledger.py` | Adjacent Run selection and storage, not a missing-contract reader or the collector paging fix. Preserve its legitimate separate persistence. |
| `tests/sweep/test_probes_allowlist.py` | Existing >50-worker, 101/250-worker paging, threaded equality, gap reporting, contract-path and removed-worktree checks should be reused, not duplicated. |
| `tests/sweep/test_classify.py` | Pins both the tail-only finished exception and today's missing-contract unknown fallback. Extend or revise only after the wording decision. |
| `tests/sweep/test_report.py`, `tests/sweep/test_cli_contract.py`, `tests/sweep/test_readonly.py` | Text/JSON, public command behavior and read-only boundaries for regression validation. |
| `src/superclaude/commands/sweep.md`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, `src/superclaude/core/WORKER-CONTRACT.md` | Installed command/skill and WC-16 coordinator behavior; retain the five-minute minimum and no autonomous cleanup or retry from a label. |
| `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md` | Original 264-row baseline; distinct-ID evidence was measured from its classification section, with overlap explained in the analysis. Earlier linked `20261117-054100-sweep.md` also exists. |
| [PR #937](https://github.com/IronbellyOrg/IronClaude/pull/937), [PR #945](https://github.com/IronbellyOrg/IronClaude/pull/945), [PR #948](https://github.com/IronbellyOrg/IronClaude/pull/948) | Delivered scale, finished/tail and contract-path fixes; do not reimplement the former fixed-50/single-page behavior. |
| [Issue #766](https://github.com/IronbellyOrg/IronClaude/issues/766), [issue #954](https://github.com/IronbellyOrg/IronClaude/issues/954) | #766's published live result is 1 finished/343 unknown report rows on a 195-worker Run; its accepted historical losses are not recoverable work here. #954 proposes future contract retention and a checked sweep fallback; it is not implemented behavior in this baseline. |
| [Parent #534](https://github.com/IronbellyOrg/IronClaude/issues/534), [program #339](https://github.com/IronbellyOrg/IronClaude/issues/339) | Sweep follow-up and orchestration context. Keep accepted FIN-F7/D-01 limitations outside this change; finishing #590 does not close the parent tracker. |

Baseline caution: the Coordinator working copy is older than the inspected default branch. Validate or implement against the default-branch fixes, not the stale local source. Existing tests were inspected, not executed; related live results are attributed to published records rather than a new runtime observation.

## Analysis

- [Standard-depth sweep analysis and original cause split](analysis/analyze-sweep.md)
- [Accuracy check and claim-by-claim evidence](accuracy-check.md)

```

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

### tests/commands/test_sweep_command.py:523-532

```python
def test_sweep_command_says_report_columns_are_observations_not_advice():
    assert _REPORT_FACTS_SENTENCE in _text(_COMMAND).split("## Triggers", 1)[0]


def test_sweep_skill_boundaries_say_report_columns_are_observations_not_advice():
    assert _REPORT_FACTS_SENTENCE in _section(_text(_SKILL), "## Boundaries")


def test_sweep_command_says_phase1_stalled_and_fenced_zero_means_nothing():
    assert _PHASE1_SENTENCE in _text(_COMMAND).split("## Triggers", 1)[0]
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
| INF-010: Keep accepted FIN-F7/D-01 limitations outside this change | 32 | Task 5 | 0.222 | none |
| INF-011: One docstring still quotes the obsolete fixed cap. | 19 | Task 5 | 0.714 | containment |
| INF-012: should be reused, not duplicated | 25 | none | 0.0 | none |
| INF-013: A matched new live run for #590's original Run is Not known yet. | 13 | Task 6 | 0.7 | containment |
| INF-014: 2 hours for bounds/acceptance documentation | 13 | Task 1 | 0.4 | none |
| INF-015: Preserve its legitimate separate persistence. | 24 | Task 1 | 0.25 | none |
| INF-016: #590 remains a bounded sweep-only follow-up, not a new contract-storag | 13 | Task 1 | 0.333 | none |
| INF-017: 2 hours for an authorized live comparison and evidence review | 13 | Task 6 | 0.571 | none |
| INF-018: its accepted historical losses are not recoverable work here | 31 | none | 0.0 | none |

