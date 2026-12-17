```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.77          # mean of the two reviewer-card calibrations (0.78, 0.76); the tier-1 card scored 0.83
citations_total: 58
citations_revalidated: 58
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): plan TASK-WF-issueSummary-20261210-135541

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261210-135541/source.md`
Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261210-135541/TASK-WF-issueSummary-20261210-135541.md`
Plan verdict: **FAIL** (2 Blocking, 7 Medium, 4 Note). Advisory: this report never edits the plan; Wave 4R of `/sc:workflow` repairs the 2 blocking findings on a copy.

Run notes (all grounded in files under this folder):

- Tier 2 was forced by the parse-density guard: the spec has 0 labeled requirement IDs and 10 inferred rows (`t1-card.md`, `artifacts/tier_decision.yaml`).
- `--t2-engine panel` (the default) fell back to the legacy reviewer rotation under rule D4, because this session's models are gateway aliases (`artifacts/tier_decision.yaml`, `panel_fallback_reason`).
- Reviewers: haiku slot as analyzer and opus slot as qa; the sonnet class (this session's executor class) was removed from the rotation. Both reviewers ran as the read-only `reflect-reviewer` agent. One reviewer reported a non-Anthropic model name, so `t2_vendor_diversity` is `multi`.
- Calibrator class: sonnet, disjoint from the reviewers (`calibrator_diversity: full`); it equals the executor class, so the executor/calibrator pair is not disjoint.
- Wave 4 ran the real `sc-adversarial-protocol` (convergence 1.00, `fallback_mode: false`; return contract at `adversarial/adversarial/return-contract.yaml`; the merged card is `adversarial/merged-reviewer-card.md`). The first debate agent was stopped from outside this session and then resumed from outside it; the finished run is the resumed one. Messaging the Round 1 agents was refused by the launch guard, so Round 2 used fresh agents with a Round 1 summary.
- Skipped, by design of this run: reuse-auditor (UC-2 chain only), the memory-file writes of section 6.3 (best-effort; no memory file was read or written), and Tier 3 (`--remediate` not passed).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Add read-only Run discovery with explicit then bound then unique project-objective precedence, ..." | source.md:12 | containment 0.64, Task 2 |
| INF-002 | "Resolve the Run before the sweep, route sweep and delivery through the same selected id, ..." | source.md:13 | containment 0.62, Task 3 |
| INF-003 | "Add the mocked CLI regression before the fix and cover explicit and bound precedence, ..." | source.md:14 | 0.52 on one task; covered across Tasks 1 and 4 |
| INF-004 | "Explain project Run lookup before restart rebinding and require the objective prefix on newly authorized Runs ..." | source.md:15 | containment 0.76, Task 5 |
| INF-005 | "Run the targeted asks, sweep and contract checks, default suite, lint and sync checks, and inspect the scoped diff." | source.md:16 | 0.39; default suite and repo-wide lint unmapped (finding M1) |
| INF-006 | "Zero or several matches send nothing and print a diagnostic that names `--run` as the workaround." | source.md:24 | containment 0.70, Task 4 |
| INF-007 | "An explicit `--run` wins, then the terminal's bound Run, then the single Run ..." | source.md:24 | containment 0.80, Task 3 |
| INF-008 | "Automation recreation and the precheck cost are out of scope." | source.md:24 | carried by the plan's Constraints section |
| INF-009 | "... must stay unchanged." (`net.py`) | source.md:34 | carried by the plan's Constraints section |
| INF-010 | "Pin the Run-rule wording and safety clauses; must keep passing unchanged." | source.md:40 | containment 0.67, Task 5 |

`coverage_pct`: null (no parsed rows). `coverage_pct_union`: 0.6 by containment (6 of 10); the four misses were read by hand (one real gap, three covered in substance). No INF row was dropped by the evidence validator.

## Deviations (findings against the plan)

Findings are graded by consequence, not label. Full rows with evidence and the effect of each correction: `adversarial/merged-reviewer-card.md` (every cited line re-read by the evidence validator: 58 FOUND, 2 PARTIAL, 0 UNFOUNDED).

### Blocking

- **B1 (Safety).** Task 1 and Task 4 run the CLI against the developer's real Run ledger: `--ledger` moves only the ask ledger (`src/superclaude/cli/asks/commands.py:50-53`), and a complete scan calls `record_scan` on `run_ledger.ledger_path(None)` (`src/superclaude/cli/asks/relay.py:211-212`, `:233-234`; `src/superclaude/cli/sweep/ledger.py:538-550`), which `net-status` reads (`commands.py:82-83`). The plan's line "it passes `--ledger` so nothing outside `tmp_path` is written" is false. Fix: set `SUPERCLAUDE_RUN_LEDGER` to a file under `tmp_path` for every test, including the red run.
- **B2 (Missing).** `probes.bind_run` raises one `BindingError` for "no Run bound" and for "Orca unavailable" (`src/superclaude/cli/sweep/probes.py:472-482`); Task 3 does not say how to tell them apart, so a failed binding read can fall into project discovery. Fix: discovery only after a confirmed "no Run bound"; an unreadable binding sends nothing; add the mocked case to Task 4.

### Medium (follow-up candidates; never repaired by workflow)

- M1 no default suite or repo-wide `make lint` task (spec line 16); M2 Task 5 does not reconcile the restart lookup with the existing "several listed Runs: stop and report" bullet; M3 the Constraint says Orca is reached only through `orca_runner` but Task 3 uses `probes.bind_run`; M4 with a bound Run the sweep can still pick another Run from the ledger, and `single_run` accepts it; M5 discovery runs outside `check`'s fail-open `try`, and a missing Orca binary can exit 1 under `--check`; M6 Task 1 patches an origin seam that Task 2 creates later and never names; M7 the new reads can push the precheck past its 120 s limit.

### Note

- N1 Task 4's mutation check leaves no saved output; N2 spec lines 35, 41 and 44 have no INF row (covered in substance); N3 Task 5's `.claude` status check cannot fail, "near 300 lines" has no threshold, no `Depends on` line; N4 plan line 46 leaves open which rows get id validation.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 58` = 0.00

Zero-drop flag: the validator dropped nothing out of 58 citations, which the protocol treats as an audit flag, not a clean signal. What it checked: every cited range was re-Read; absence claims were checked by reading the whole plan and searching `tests/`; no code was run, so runtime claims (for example an uncaught exception exiting 1) are read from code only. Two PARTIAL rows (M5, N2) are Medium and Note and nothing rests on them.

## Recommendations

### Recommendation R-001: Isolate the Run ledger in the new tests
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261210-135541/TASK-WF-issueSummary-20261210-135541.md` (Task 1 and Task 4), then `tests/asks/test_run_discovery.py` at implementation
- **Change:** an autouse fixture sets `SUPERCLAUDE_RUN_LEDGER` under `tmp_path`; the acceptance line says no file outside `tmp_path` is created or changed.
- **Verifier:** at implementation, run the new tests with the real ledger path absent and confirm no file appears under the state folder; re-Read Task 1's acceptance bullets.
- **Linked deviation(s):** B1
- **Priority:** P0

### Recommendation R-002: Separate "no Run bound" from "binding unreadable"
- **File:** same plan (Task 3, Task 4)
- **Change:** name how the two cases are told apart without editing `probes.py`, and add the failed-binding mocked case.
- **Verifier:** `uv run pytest tests/asks/test_run_discovery.py -q` includes that case; re-Read Task 3 and Task 4.
- **Linked deviation(s):** B2
- **Priority:** P0

### Recommendation R-003: Run the default suite and repo-wide lint once at the end
- **File:** same plan (Task 5 acceptance criteria)
- **Change:** add `uv run pytest -q` and `make lint` with output saved under `./artifacts/` and unrelated failures recorded, not repaired.
- **Verifier:** `grep -n "make lint" <plan>` finds the bullet.
- **Linked deviation(s):** M1 (Medium; not repaired by workflow, so an executor does it by hand)
- **Priority:** P1
