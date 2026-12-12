# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261210-135541/source.md
Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261210-135541/TASK-WF-issueSummary-20261210-135541.md

## Coverage

- Parsed requirement IDs (R-, REQ-, SPEC-, T-): 0 (the spec is an issue summary with no labeled IDs).
- Inferred requirement rows (Pass 2): 10 (INF-001 to INF-010), each quote-pinned to a spec line in `source.md`.
- Containment match (>= 0.6 content words in a single task): 6 of 10 (INF-001, 002, 004, 006, 007, 010). `coverage_pct` is null (no parsed rows); `coverage_pct_union` is 0.6.
- The four containment misses, read by hand against the plan:
  - INF-005 (`source.md:16`, "Run the targeted asks, sweep and contract checks, default suite, lint and sync checks, and inspect the scoped diff"): the plan runs `tests/asks/`, `tests/sweep/`, the three contract test files, `ruff` on touched paths and `make verify-sync`, but no task runs the default (full) suite or `make lint` for the whole repo. A real gap against the spec's own validation item.
  - INF-003 (`source.md:14`, the test matrix): its content is split between Task 1 (red test) and Task 4 (matrix), so no single task reaches 0.6. Covered in substance.
  - INF-008 (`source.md:24`, "Automation recreation and the precheck cost are out of scope") and INF-009 (`source.md:34`, `net.py` "must stay unchanged"): carried by the plan's `## Constraints` section, which is not a task. Covered in substance.

## Grounding checks of the plan against the code

- `relay_command()` builds `functools.partial(relay.run_sweep, run_opt)` before the mode branch (`src/superclaude/cli/asks/commands.py:53`), so Task 3's insertion point is real.
- `relay.send` binds `sender=orca_send` as a default argument (`src/superclaude/cli/asks/relay.py:224`); Task 1 therefore patches `relay.orca_runner`, which `orca_send` calls (`relay.py:167`). Correct.
- `single_run()` reads `payload["scope"]["runs"]` (`relay.py:130`); the real sweep writes `ctx.runs` there (`src/superclaude/cli/sweep/report.py:937`), and an explicit `--run X` makes `ctx.runs == (X,)` (`src/superclaude/cli/sweep/commands.py:548`: the binding branch runs only when `runs` is empty). So passing the resolved id as `--run` does give delivery the same id. Task 1's test replaces `relay.run_sweep` with a recorder whose payload is hand-built, so it proves the id reaches the sweep call, not that the real sweep echoes it.
- `probes.bind_run(budget)` raises `BindingError` for both "no Run bound" and "Orca unavailable" (`src/superclaude/cli/sweep/probes.py:472-482`); Task 3 treats both as "not bound" and goes on to the project lookup. A transient Orca failure at the binding call therefore reads as unbound; the later `run-list` call then fails the same way and is reported as unreadable, so no wrong Run is chosen.
- `orca_runner` (`src/superclaude/cli/sweep/ledger.py:208`) has no argument allowlist, while `probes._orca` does (`probes.py:62` lists only `run-current` among Run verbs); Task 2's use of `orca_runner` for `run-list` is the working pattern (`ledger.py:325`).
- `parse_origin` (`src/superclaude/cli/issue_watch/launch.py:351`) accepts only `https://github.com/` and `git@github.com:` URLs; any other origin form is a failure, which Task 2 reports as unreadable. Fail-closed, as the issue asks.
- WORKER-CONTRACT.md exists once under `src/superclaude/core/`; no tracked mirror exists (Glob over the repo found copies only under `.dev/` experiment folders and the ignored `.venv`). Task 5's "four allowed files" holds.
- The pinned wording in `tests/skills/test_worker_contract.py:711-722` (eight phrases) is untouched by Task 5's two additions, which sit in the restart bullet and the `run-create` bullet and keep those phrases.

## Risks

- Under `--check`, a missing or ambiguous project Run now exits 0 (run the paid agent) with a stderr diagnostic. Before the change the sweep fell back to ledger Runs and could exit 1. With a missing Run the automation's paid agent runs every 5 minutes until `--run` or a correctly named objective exists. The issue puts precheck cost out of scope; the plan states the behaviour but does not name the cost.
- Matching is case-sensitive on the origin name; GitHub names are case-insensitive. A coordinator objective written `COORD-ironclaude` would read as missing. The plan records the choice in a docstring (Task 2).
- The plan has no task that runs the whole default test suite (see INF-005).

## Recommendations

- Add the default suite (`uv run pytest -q`, or `make test`) and `make lint` to the acceptance criteria of Task 5, with unrelated failures recorded rather than repaired (matches `source.md:16`).
- State in Task 3 that a failing `--check` discovery exits 0 and that this can raise paid precheck runs while the project Run is missing.
- Verification: `grep -n "default suite\|make test" <plan>` finds the new bullet; `uv run pytest -q` output is saved under ./artifacts/.

## Self-report

reviewer_model_self_report: claude-gw-tier1b (the session model; same class as the plan's author)
