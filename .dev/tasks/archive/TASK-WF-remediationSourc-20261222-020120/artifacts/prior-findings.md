```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.86
citations_total: 34
citations_revalidated: 34
citations_dropped: 0
citations_inferred: 7
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): issue 560 plan

## In plain words

Background: This review checked a three-task plan that makes `eval run` print its own command name in the coverage-failure message, against the spec the plan was built from. Two independent reviewers (Opus and Haiku classes) read it, a debate merged their cards, and a probe looked for hidden gaps.
What each answer does: Repair the plan (recommended): a corrected plan package replaces this one and then runs. Run it as written: Task 1 and Task 3 contradict each other on a tree that passes the repository's format check, and the spec's "Makefile test and lint commands pass" line has no check. No other answer is open.
Risks: Skipping the repair means an executor either breaks CI's format check or breaks Task 3's own line-number check, and the spec's Makefile bullet goes unchecked.

## Verdict

**FAIL: 2 Blocking, 2 Medium, 6 Note findings** (merged verdict: `adversarial/adversarial/merged-output.md`; reflect-level file: `adversarial/merged-verdict.yaml`). The plan delivers all five parsed requirements (REQ-560001 to REQ-560005) by ID, but two acceptance conditions fail as written.

Tier path: Tier 2 (heterogeneous ensemble plus adversarial merge). Escalation rule 4 fired: three domains (code, tests, docs). Rule 5 also applies (`S_dev_density` 0.25 is above 0.20), and the parse-density guard fired (`coverage_degraded: parsed-sparse`, 7 inferred rows against 5 parsed), so no Tier 1 stop was possible.

## Coverage

- Parsed requirements: 5 of 5 mapped by ID (REQ-560001, 560002 and 560003 to Task 1 at tasklist line 28; REQ-560004 to Task 2 at line 45; REQ-560005 to Task 3 at line 61), so `coverage_pct` is 1.0.
- Union (parsed plus inferred): 9 of 12, `coverage_pct_union` 0.75; unmatched: INF-005, INF-006, INF-007. They are plan-wide constraints that sit in the plan's `## Constraints` section, which the single-task containment rule cannot see.
- `S_scope` 3 tasks, `S_domains` 3, `S_dev_density` 0.25. Full matrix: `artifacts/coverage-map.yaml`.

## Findings

### B1 (Blocking, Decision): the formatter wraps the doctor call

`src/superclaude/cli/eval/commands.py:920` is `click.echo(_format_coverage_missing_roster(coverage_result), err=True)` at 78 characters; adding the label `, "eval doctor"` makes it 93, over the 88-character limit at `pyproject.toml:176`. `pyproject.toml:199` ignores E501, so the plan's `ruff check` passes, but `.github/workflows/test.yml:104-106` runs `ruff format --check src/ tests/`. The formatter wraps the call to 3 lines (a probe ran `ruff format --diff` without writing), so every later line moves by exactly 2. The plan's own checks then conflict: the "diff shows only ..." bullet at plan line 34 and the "gate cite ... still accurate" bullet at plan line 68.
Repair: put `uv run ruff format --check` on `commands.py` in Task 1, on the test file in Task 2, allow the wrap in Task 1's diff wording, and have Task 3 re-read and correct the gate cite after Task 1.

### B2 (Blocking, Missing): no repository-wide Makefile check

`source.md:24` requires that "the repository's own test and lint commands from the Makefile pass". The plan's checks at plan line 36 and plan line 53 run only the two coverage test files and single-file `ruff check`. `Makefile:13-15` runs the whole suite and `Makefile:48-50` runs `lint-architecture` then `ruff check .`.
Repair: add `make test` and `make lint` to Task 2's acceptance (the last code-touching task), not as a verification-only task.

### M1 (Medium): other cites in the guide shift

After the wrap, other `commands.py` cites at line 921 or later in `docs/testing/v5.0.0/user/D15-eval-harness.md` move by 2, including line 28 (`1828`) and the doctor row at line 543 (`919-921`), while the plan forbids touching the doctor rows. Task 3 needs one rule for these cites (re-point them, or correct only lines 28 and 461 and say the rest follow the 5.0.0 code).

### M2 (Medium): `make test` baseline and an in-place mutating test

This worktree has no `.claude/skills` or `.claude/agents` mirror (CI runs `make sync-dev` before pytest, `.github/workflows/test.yml:36-38`), so `make test` is probably red before any edit. `tests/cli/test_verify_sync_hooks.py:7-12` states that it rewrites tracked source files in place. Repair: run `make sync-dev`, save the failing test ids as a baseline before Task 1, and check at the end that only the three planned files changed. The full `make test` was not run during this review (unverified).

### Notes (N1 to N6)

- N1: the coverage matrix has no row for the downstream-closure sentence at `source.md:41` (marks hardening not applicable; no product change).
- N2: `source.md:26` ("No new lint or type errors introduced") has no command to map to: no repository gate runs `mypy` (it is listed at `pyproject.toml:55` but not run by the Makefile or CI). The plan should say so in one line.
- N3: Task 2's "line 191" cite goes stale once Task 2 adds lines above it. N4: Task 1's diff wording must allow the 3-line wrap (B1).
- N5: local `ruff` is 0.17.7 against the pinned 0.15.20 (`pyproject.toml:54`); run `ruff format --check` only on the two edited files. N6: use `startswith` on the whole stderr in Task 2's first-line check, not `splitlines()[0]`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | `src/superclaude/cli/eval/commands.py` — add a required `command: str` parameter to `_format_coverage_missing_roster` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-013107/source.md:13 | Task 1 (containment 1.0) |
| INF-002 | `tests/cli/eval/test_coverage_gate_integration.py` — make the `eval run` test | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-013107/source.md:14 | Task 2 (0.903) |
| INF-003 | `docs/testing/v5.0.0/user/D15-eval-harness.md` — update line 28 | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-013107/source.md:15 | Task 3 (1.0) |
| INF-004 | The tests in tests/cli/eval/test_coverage_gate.py and tests/cli/eval/test_coverage_gate_integration.py pass (34 passed before the change) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-013107/source.md:24 | Task 1 (0.75); the Makefile clause is B2 |
| INF-005 | The change is limited to the files listed under Files. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-013107/source.md:25 | none (in plan Constraints) |
| INF-006 | No new lint or type errors introduced. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-013107/source.md:26 | none (see N2) |
| INF-007 | Out of scope, do not change: the other `eval doctor:` literals in commands.py | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-013107/source.md:27 | none (in plan Constraints) |

## Ensemble, calibration and degradations

- Reviewers: `reflect-reviewer` agents on the opus alias (analyzer) and the haiku alias (qa); the sonnet class, which authored the plan, was excluded under the executor-class rule. Calibrated confidence: card 1 0.89, card 2 0.82; the Tier 1 card 0.71.
- Merge: `sc-adversarial-protocol` Mode A, depth standard, convergence 1.0 (11 of 11 diff points), invariant probe 15 findings with 0 HIGH unaddressed, scoring validator exit 0. Base: reviewer 1 (0.911 against 0.810).
- Degraded components: `t2_vendor_diversity: single` (all aliases are one vendor family); `t2_engine_effective: legacy` because the gateway aliases are not the panel's pinned model ids (`panel_fallback_reason: gateway`); the calibrator class (sonnet) equals the executor class, so the three-way partition is degraded (`calibrator_diversity: full` against reviewers only); `executor_class_source: log-heuristic` (this session model).
- Disclosure: before Wave 0 the plan author added `Covers:` lines (requirement ids) to the three tasks, after noticing the deterministic matcher maps parsed rows by id token only. It was a plan-author correction made before any review finding existed, not a remediation.
- Not run: `make test`, the full lint of the test suite, `ruff` itself on the edited text beyond the probe's `--diff`; deviation-pattern memory was not written to the tracked `docs/memory/reflect/` file to keep this issue's change set to its three files.

## Recommendations

1. Run the surgical plan repair for B1, B2, M1 and M2 (workflow Wave 4R): add the format checks to Task 1 and Task 2, add `make sync-dev`, baseline, `make test` and `make lint` to the acceptance criteria, give Task 3 a cite rule, and state the no-type-check fact.
2. Re-review the repaired plan once (final review), then run `/sc:implement` on it.
